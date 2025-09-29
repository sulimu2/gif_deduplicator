# 贡献指南

欢迎为GIF去重工具项目做出贡献！我们感谢所有的贡献，包括错误报告、功能请求、代码改进和文档更新。

## 如何贡献

### 报告问题
- 使用GitHub Issues报告bug或提出功能请求
- 提供详细的问题描述和复现步骤
- 如果是bug报告，请包含操作系统、Python版本等信息

### 提交代码
1. Fork本仓库
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开Pull Request

### 开发环境设置
```bash
# 克隆仓库
git clone https://github.com/sulimu2/gif_deduplicator.git
cd gif_deduplicator

# 确保使用Python 3.7+
python3 --version

# 运行测试
python3 gif_deduplicator.py
```

## 代码规范

### Python代码风格
- 遵循PEP 8规范
- 使用有意义的变量名和函数名
- 添加适当的注释和文档字符串
- 保持代码简洁和可读性

### 提交信息规范
- 使用清晰的提交信息
- 描述更改的内容和原因
- 如果是修复bug，请引用相关issue编号

## 功能开发指南

### 新增功能
- 确保新功能与现有代码兼容
- 添加相应的测试用例
- 更新README.md文档

### 性能优化
- 优先考虑内存使用效率
- 对大文件处理进行优化
- 保持代码的可维护性

## 测试要求

- 新功能必须包含测试用例
- 确保所有现有测试通过
- 测试应覆盖边界情况和异常情况

## 文档更新

- 所有公共API都需要文档说明
- 更新README.md以反映新功能
- 添加使用示例和代码示例

## 问题分类

### 优先级
- **高优先级**: 安全漏洞、严重bug
- **中优先级**: 功能改进、性能优化
- **低优先级**: 文档更新、代码重构

## 联系方式

如有问题或建议，请通过以下方式联系：
- GitHub Issues: [项目Issues页面](https://github.com/sulimu2/gif_deduplicator/issues)
- 邮箱: [您的邮箱地址]

感谢您的贡献！