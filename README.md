# ComfyUI Wan 2.2 Action Transfer Pro (12G VRAM Fixed Workflows)

针对 **12G 显存（如 RTX 3060 12G）** 在运行 ComfyUI **Wan 2.2 Action Transfer（动作迁移）** 时常见的 **11 秒长片段长度/FPS 不匹配、节点断连与显存溢出** 问题整理的修复版工作流与依赖校验工具集合。

---

## 文件清单

- `Wan_Action_Pro_v5_Fix.json`：主力稳定版工作流，修复 11s 视频长度与 FPS 帧率同步问题，适配 12G 显存。
- `Wan2.2 Animate动作迁移V6.1（自动尺寸） (1).json`：带自动尺寸对齐的 V6.1 动作迁移工作流。
- `动作迁移_本地原效果复刻版_v4 (2).json` / `动作迁移【可抖X】 (1).json` / `动作迁移 (1).json`：多版本动作迁移工作流参考。
- `validate_comfy.py`：工作流 JSON 节点与连线自检脚本。
- `修复依赖环境.bat`：Windows ComfyUI 便携包一键补全 `ultralytics`、`imageio-ffmpeg`、`numexpr` 与 `ComfyUI-Manager`。

## 快速使用

1. 将 `.json` 工作流拖入 ComfyUI 即可加载。
2. 如缺失依赖，将 `修复依赖环境.bat` 复制到 ComfyUI 根目录（与 `python\`、`ComfyUI\` 同级）双击运行并重启 ComfyUI。
3. 可搭配 [lumen-comic-studio](https://github.com/gonewiththesakura-creator/lumen-comic-studio) 先完成多视角角色定妆，再导入本工作流进行动作迁移。

## 一键整合包与 12G 显存实战指南

如果你希望省去手动配置与踩坑，获取 **Lumen Comic Studio（5,300 资产库）+ Wan 2.2 修复版工作流合集 + 《12G 显存调优与云端运行指南》** 打包版：
- 👉 爱发电直达：[AI漫剧人物设定+ComfyUI Wan 2.2动作迁移实战整合包（¥39）](https://afdian.com/item/20a7e1dcef0011f1950f525400c8052f)
