# Hi, I'm Yuhong Chen 👋

**Embodied AI & Dexterous Manipulation Researcher** · B.Eng. EEE (2nd Major in Data Analytics) @ **NTU Singapore** · Exchange @ **UIUC ECE**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-leoyuhong-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/leoyuhong)
[![Email](https://img.shields.io/badge/Email-E230131%40e.ntu.edu.sg-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:E230131@e.ntu.edu.sg)
[![NTU](https://img.shields.io/badge/NTU%20Singapore-EEE%20%26%20Data%20Analytics-181C62?style=flat-square)](https://www.ntu.edu.sg/)

---

### Research Vision — *From Perception to Closed-Loop Dexterity*

I work on **generalizable dexterous manipulation** across embodiments, focusing on:
- **Embodiment-Agnostic Representations** — surface-patch & relative SE(3) interaction abstractions for zero-shot transfer to unseen hands
- **Scalable Simulation & Data Flywheels** — distributed RL/kinematic grasp synthesis and sim-to-real evaluation loops
- **Visuo-Tactile Closed-Loop VLA** — self-refining manipulation policies using high-frequency tactile feedback at contact
- **Programmable Video World Models** — turning physical priors from video models into actionable planners and physics-informed evaluators

---

### Research & Engineering Experience

- **RoboScience** · *Algorithm Intern (Manipulation Foundation Models)*, supervised by Prof. Lin Shao *(May 2026 – Present)*
  - Co-author of **PaTRO-Grasp** (*Zero-Shot Cross-Embodiment Dexterous Grasping with Surface Patches*, under review)
  - Trained a unified 200M-parameter Graph Transformer Diffusion Policy across **12 embodiments** (11 dexterous hands + 1 gripper), reaching **89% mean real-world success**
  - Built a **280-GPU (35-node)** distributed RL & kinematic grasp data flywheel generating **250M+ grasp samples** and **10.6M+ verified tiny-object grasps** (down to 1 × 1 × 1 cm³)
- **PINE Lab, NTU** · *Final Year Project*, supervised by Prof. Ziwei Wang *(Aug 2026 – Present)*
  - **Self-Refining Vision-Language-Action Models via Internal Feedback** — high-frequency visuo-tactile failure detection and online recovery on the Sharpa dexterous hand
- **Delta–NTU Corporate Lab** · *Robotics Intern (ML & Perception)* *(Jun 2025 – Jan 2026)*
  - Built an on-device **VLM + ROS 2** inspection stack on NVIDIA Jetson Orin (OWLv2 + RGB-D + Nav2 + Gemma 3 VLM-as-a-judge), achieving **~97% detection** and **~83% approach** across ~70 field trials
- **NTU URECA** · *Undergraduate Researcher*, supervised by Dr. Ji-Jon Sit *(Aug 2024 – May 2025)*
  - Few-shot out-of-distribution (OOD) rainforest species detection on 8-band UAV imagery with CLIP ViT-B/32 + Prototypical Networks (**84% OOD accuracy, +20%**)

---

### Selected Open-Source & Coursework Projects

| Project | Focus | Highlights |
| :--- | :--- | :--- |
| [**Portable-film-digitizer**](https://github.com/ForthgoerGa/Portable-film-digitizer) | Embedded · Agentic CV | Portable multi-format film scanner (35mm / 120 / Instax) with one-click Wi-Fi capture & agentic cloud post-processing *(UIUC ECE 445)* |
| [**llm-prefix-cache-analysis**](https://github.com/superAttention/llm-prefix-cache-analysis) | LLM Inference Systems | Radix-tree prefix-cache eviction benchmarks vs. Tree-Constrained Belady oracle on ShareGPT traces · [Interactive Report](https://superattention.github.io/llm-prefix-cache-analysis/report_site) |
| [**video_moderation_alignment**](https://github.com/superAttention/video_moderation_alignment) | Multimodal Alignment | End-to-end video safety alignment pipeline (SFT + DPO on Qwen3-VL) with structured outputs & over-refusal evaluation |
| [**ReCAP-Cosmos-Policy**](https://github.com/ForthgoerGa/ReCAP-Cosmos-Policy/tree/feat/qwen3-vl-emb-retrieval) | Embodied Retrieval | Multimodal Qwen3-VL & Wan VAE visual/state retrieval ablations for retrieval-augmented residual robot policies |
| [**COIL-20 Sparse-View Classification**](https://github.com/ForthgoerGa/COIL-20-sparse-view-object-classification-IE4476) | Computer Vision | From-scratch NumPy/SciPy comparison of PCA, Fisherface (PCA+LDA), and Eigenfeature Regularisation across sparse viewpoints *(NTU IE4476)* |
| [**ProtoNet Few-Shot OOD Detection**](https://github.com/ForthgoerGa/Prototypical-Network-Based-Out-of-Distribution-Species-Detection-for-Rainforest) | Few-Shot · OOD | CLIP ViT + Prototypical Networks with overlap reduction for tropical rainforest UAV species detection *(NTU URECA)* |

---

### Technical Stack

- **Robotics & Simulation:** ![ROS 2](https://img.shields.io/badge/ROS_2-22314E?style=flat-square&logo=ros&logoColor=white) ![Isaac Sim](https://img.shields.io/badge/Isaac_Sim_%2F_Lab-76B900?style=flat-square&logo=nvidia&logoColor=white) ![Gazebo](https://img.shields.io/badge/Gazebo-FF6600?style=flat-square) ![cuRobo](https://img.shields.io/badge/cuRobo-76B900?style=flat-square) ![Nav2](https://img.shields.io/badge/Nav2-22314E?style=flat-square)
- **AI & Learning:** ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white) ![PPO / RL](https://img.shields.io/badge/PPO_%2F_RL-4B8BBE?style=flat-square) ![Diffusion & VLA](https://img.shields.io/badge/Diffusion_%26_VLA-6E40C9?style=flat-square) ![VLMs](https://img.shields.io/badge/VLMs_%26_OVD-008080?style=flat-square)
- **Systems & Languages:** ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![C++](https://img.shields.io/badge/C%2B%2B_%2F_C-00599C?style=flat-square&logo=cplusplus&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black) ![Distributed GPU](https://img.shields.io/badge/Distributed_GPU_Pipelines-333333?style=flat-square)

---

### Community & Leadership

- **Garage@EEE (NTU)** · Committee Member — Led hands-on Git & GitHub onboarding workshops for incoming engineering students
- **EEE MLDA (NTU)** · Academics Subcommittee — Organized & taught PyTorch/NLP sessions (*LEARNOVA Workshop 4/7*)
- **NTU Chinese Debate Team** · Official Member — Second Prize, 10th CDPA Debate Championship
