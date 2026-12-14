<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg" />
  <img alt="Asparyame · 阿斯巴盐" src="./assets/header-light.svg" width="100%" />
</picture>

<br />

你好，我是 **阿斯巴盐 (Asparyame)**，当前主要关注大模型推理系统、强化学习后训练基础设施（RL Infra）与 Agent 工程，喜欢通过源码拆解、公式推导和实测 Profiling 进行复杂的系统分析。

Hi, I'm **Asparyame**, currently focusing on **LLM inference systems**, **RL post-training infrastructure (RL Infra)**, and **Agent engineering**. I enjoy analyzing complex systems through source walkthroughs, mathematical derivations, and hands-on profiling.

---

### Focus / 关注方向

| Area / 方向                                                                        | Notes & Topics / 专栏内容                                                                                                                                                                  |
| :--------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[RL Infra](https://asparyame.github.io/blog/rl-infra/)**                    | GRPO/DAPO algorithm–system constraints, veRL + Ray data-plane internals, Megatron-LM 5D parallelism. <br /> 强化学习后训练基建：算法系统约束、Ray/veRL 传输排障与 Megatron 并行通信推导。 |
| **[LLM Inference](https://asparyame.github.io/blog/inference/)**              | Mini-SGLang source walkthroughs: forward operators, TP, Chunked Prefill, and paged Radix KV Cache. <br /> 推理系统源码拆解：前向算子、请求调度、分块 Prefill 与前缀缓存复用。              |
| **[Agent Systems](https://asparyame.github.io/blog/agents/)**                 | Agent evolution, Skills design, multi-agent repository workflows, and long-context strategies. <br /> Agent 架构与反思：演进路线、Skills 边界、仓库多 Agent 分工与长上下文工程。           |
| **[Engineering &amp; Papers](https://asparyame.github.io/blog/engineering/)** | App Infra (platform, client runtime, build pipeline), SDK craft, and ML formula derivations. <br /> 工程基建与论文推导：中台、客户端、编译构建生产线与核心算法推导。                       |

---

### Recent Writing / 最新发布

<!-- BLOG-POST-LIST:START -->

- `2026-12-13` · [Megatron-LM 5D 并行（TP / SP / PP / CP / EP）切分方式与通信量公式全解](https://asparyame.github.io/posts/rl-infra/megatron_5d_parallelism_comm_guide/)
- `2026-12-12` · [单个 Transformer 层的前向、反向计算与 Megatron 并行通信全解](https://asparyame.github.io/posts/rl-infra/transformer_forward_backward_megatron_guide/)
- `2026-12-11` · [从“750 MB/s 传输墙”到 5.6× 提速：一次 DataProto 性能排查的三次反转](https://asparyame.github.io/posts/rl-infra/stage0a_analysis/)
- `2026-12-10` · [veRL Single Controller + Ray 底层数据传输全链路解析](https://asparyame.github.io/posts/rl-infra/ray_dataproto_internals/)
- `2026-12-04` · [从 SFT 到 GRPO / DAPO：面向 RL Infra 的无 Critic 算法速通教程](https://asparyame.github.io/posts/rl-infra/grpo_dapo_for_rl_infra/)

<!-- BLOG-POST-LIST:END -->

---

<p align="center">
  <a href="https://asparyame.github.io">Blog 博客</a> ·
  <a href="https://asparyame.github.io/archive/">Timeline 时间线</a> ·
  <a href="https://asparyame.github.io/blog/">Topics 专题</a> ·
  <a href="https://asparyame.github.io/about/">About 关于</a> ·
  <a href="https://asparyame.github.io/rss.xml">RSS</a>
</p>
