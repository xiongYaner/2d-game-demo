# 2D Platformer Game Demo

一个简单的2D平台游戏demo，具有教学意义，适合初学者学习游戏开发。

## 功能介绍

1. **玩家控制**：玩家可以左右移动和跳跃。
2. **敌人**：有一个简单的敌人，会左右移动。
3. **收集品**：有一些收集品，玩家可以收集。
4. **关卡**：有一个简单的关卡，包含平台和障碍物。
5. **游戏结束**：当玩家掉出屏幕或被敌人攻击时，游戏结束。

## 技术栈

- **游戏引擎**：Unity 2022.3.0f1
- **编程语言**：C#
- **图像素材**：使用免费的游戏素材

## 项目结构

```
2d-game-demo/
├── Assets/
│   ├── Scripts/
│   │   ├── PlayerController.cs
│   │   ├── EnemyController.cs
│   │   ├── Collectible.cs
│   │   ├── GameManager.cs
│   │   └── CameraController.cs
│   ├── Sprites/
│   │   ├── Player.png
│   │   ├── Enemy.png
│   │   ├── Collectible.png
│   │   ├── Platform.png
│   │   └── Background.png
│   └── Scenes/
│       └── MainScene.unity
├── Packages/
├── ProjectSettings/
└── README.md
```

## 安装和运行

1. 克隆仓库：`git clone https://github.com/xiongYaner/2d-game-demo.git`
2. 打开Unity Hub
3. 点击"Add"按钮，选择克隆下来的项目
4. 点击"Open"按钮，打开项目
5. 在Unity编辑器中，点击"Play"按钮，运行游戏

## 学习资源

- **Unity官方文档**：https://docs.unity3d.com/
- **Unity教程**：https://unity.com/learn
- **C#教程**：https://learn.microsoft.com/en-us/dotnet/csharp/

## 贡献

欢迎大家贡献自己的代码和建议。如果您有任何疑问或需要进一步的帮助，请通过以下方式联系我：

- 提交Issue
- 发送Pull Request
- 发送邮件

## 许可证

本项目采用MIT许可证，详细内容请查看LICENSE文件。