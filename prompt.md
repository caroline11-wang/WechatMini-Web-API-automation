待办：
1. /core/config/settings.py 中从env 读取 的参数

增加一个.env file设置默认env variables
2. Playwright 支持录屏，通过 browser.new_context(record_video_dir=..., record_video_size=...) 开启。你也可以在 pytest fixture 里配置并在失败时保存视频。
将是否要开启录屏也放入settings.py的初始化参数 中，并具保存至allure report 附件中

3. 将snapshot当前 console 信息和 network信息并 保存至allure report 附件中。

### Requirement: Task CLI for Data Preparation
The framework SHALL provide a Python task CLI (JSON in/JSON out) for data setup, cleanup, and environment validation.


在mini-program-framework/openspec子目录 下，生成 搭建 mini program automation test framework的相关需求文档， 要求
1. follow openspec practice, 生成相关的openspec文档
2. mvp 版本的框架搭建存放至：mini-program-framework/openspec/changes/01-mini-program-framework-mvp：
3. 遵循 skill 所讲的principle 和工作流。




