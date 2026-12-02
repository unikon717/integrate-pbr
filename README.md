# intergratePBR

Minecraft Java 1.21.1 / NeoForge 21.1.265 客户端自动 LabPBR 生成项目。保留用户原色、透明度和作者提供的 N/S 贴图；在已有材质与结构证据支持时补充缺失通道，生成一个可选资源包。

当前基线：0.2.305-fullspanmetal-20261130（已在本地测试实例运行；视觉与异构布局泛化仍待确认）。源码来自最新 Java 与配套外置 Python，而非旧 GitHub 原型。正式轻量运行模型含五个 CPU checkpoint 和四个 JSON 参数，共 235,014 字节，需保留原文件名。

## 构建
安装 JDK 21。运行 Linux/macOS 的 ./gradlew build 或 Windows 的 gradlew.bat build。JAR 在 build/libs。无需安装本地游戏或训练模型即可编译。历史离线检查依赖私有测试素材及旧路径，未作为可移植 Gradle 任务发布。

## Python 安装
建议 Python 3.12。安装 requirements.txt 中的依赖；执行 python pbr_surface_diagnostic.py --check-install models 检查正式九项模型。原生16及严格整数倍最近邻木板可 CPU 运行；非整数重复高清木板法线需要独立旧版 SAM2 组件，缺少时延期。

## 客户端
将 JAR 放入游戏实例 mods；将 pbr_surface_diagnostic.py 放入实例 intergratepbr/，九个模型文件放入 intergratepbr/models/。将 config/intergratepbr-client.toml 中 modelProfile 设为 legacy_spbr_v1，python 指向已安装依赖的解释器，generatorScript、modelRoot、runtimeWork 和 sam2Source 使用 @instance。首次成功发布后，在资源包界面自行启用 intergratepbr_generated.zip。

## 边界
SPBR 等资源包仅作为此前开发监督，不是运行时输入。本仓库不含参考图片、第三方资源包、实验权重、SAM2/SAM3 大模型、游戏实例、个人运行记录或生成贴图。历史诊断代码保留以保证完整源码；其中路径与训练输入仅适用于原开发环境，不代表公开运行入口。

不重绘原图，不按特定模组或样本名称强化，不把参考数据和预制结果作为运行时输入。现有模型与生成策略的作用范围有限，游戏中的最终观感需实测。

License: All Rights Reserved (per existing mod metadata).