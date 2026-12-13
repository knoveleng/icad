"""In-context anomaly detector: a small transformer that reads one or more reference windows and a query and
outputs one anomaly logit per query point.

All windows are scaled by the references' pooled mean and standard deviation, so level and variance changes relative
to normal survive normalisation, then squashed with asinh so large excursions stay finite. Patches of both
segments are embedded as tokens (with a segment embedding) and attend to each other in one encoder.

With `self_view`, each query token also embeds the same patch scaled by the query's own median and mean absolute
deviation. A query far from its reference (another operating point) is squashed flat by the reference's scale; the
second view keeps its structure visible.
"""
import torch
import torch.nn as nn


class InContextDetector(nn.Module):
    def __init__(self, patch: int, d_model: int, n_layers: int, n_heads: int, d_ff: int, dropout: float,
                 max_tokens: int, use_reference: bool = True, self_view: bool = False):
        super().__init__()
        self.patch, self.use_reference = patch, use_reference
        self.embed = nn.Linear(2 * patch, d_model)           # patch values and their first differences
        self.embed_self = nn.Linear(2 * patch, d_model) if self_view else None   # the query in its own units
        self.segment = nn.Embedding(2, d_model)              # 0 = reference, 1 = query
        self.position = nn.Embedding(max_tokens, d_model)
        layer = nn.TransformerEncoderLayer(d_model, n_heads, d_ff, dropout, activation="gelu",
                                           batch_first=True, norm_first=True)
        self.encoder = nn.TransformerEncoder(layer, n_layers, norm=nn.LayerNorm(d_model), enable_nested_tensor=False)
        self.head = nn.Linear(d_model, patch)

    def _patches(self, x: torch.Tensor) -> torch.Tensor:
        diff = torch.diff(x, dim=1, prepend=x[:, :1])
        return torch.cat([x.unfold(1, self.patch, self.patch), diff.unfold(1, self.patch, self.patch)], dim=-1)

    def _tokens(self, x: torch.Tensor, segment_id: int) -> torch.Tensor:
        patches = self._patches(x)
        pos = torch.arange(patches.shape[1], device=x.device)
        return self.embed(patches) + self.position(pos) + self.segment.weight[segment_id]

    def forward(self, ref: torch.Tensor, query: torch.Tensor) -> torch.Tensor:
        """ref: (B, R) or (B, K, R) for K reference windows; query: (B, L); R and L multiples of the patch length.
        Returns logits (B, L)."""
        if ref.dim() == 2:
            ref = ref[:, None]
        if self.use_reference:
            mean, std = ref.mean(dim=(1, 2))[:, None], ref.flatten(1).std(dim=1, keepdim=True)
        else:  # ablation: the query is normalised by itself and the reference is never seen
            mean, std = query.mean(dim=1, keepdim=True), query.std(dim=1, keepdim=True)
        norm = lambda x: torch.asinh((x - mean) / (std + 1e-5))
        q = self._tokens(norm(query), 1)
        if self.embed_self is not None:
            centre = query.median(dim=1, keepdim=True).values
            spread = (query - centre).abs().mean(dim=1, keepdim=True)
            q = q + self.embed_self(self._patches(torch.asinh((query - centre) / (spread + 1e-5))))
        if self.use_reference:  # every reference window is tokenised with the same positions: they are a set
            r = self._tokens(norm(ref.flatten(1)).view(-1, ref.shape[2]), 0).view(len(ref), -1, q.shape[2])
            tokens = torch.cat([r, q], dim=1)
        else:
            tokens = q
        out = self.encoder(tokens)[:, -q.shape[1]:]
        return self.head(out).flatten(1)


def count_parameters(model: nn.Module) -> int:
    return sum(p.numel() for p in model.parameters())
