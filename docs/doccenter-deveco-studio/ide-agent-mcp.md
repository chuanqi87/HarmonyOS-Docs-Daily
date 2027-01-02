[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-agent-mcp)

[]()[]()  
# 模型上下文协议（MCP）配置
 

[]()[]()
#### 功能介绍

从DevEco Studio 6.0.1 Beta1开始，CodeGenie支持配置模型上下文协议（Model Context Protocol，简称MCP）。MCP是一种开放协议，允许大型语言模型（LLMs）访问自定义的工具和服务，可以通过部署MCP Server并将其集成到自定义智能体中来使用。关于 MCP 的更多信息，请参考 [MCP 官方文档](https://modelcontextprotocol.io/introduction)。
 
从DevEco Studio 6.1.0 Beta2开始，支持在MCP配置界面添加Node (npx) Path和Python (uvx) Path，以及支持从MCP Market添加MCP工具。
 
 
[]()[]()
#### [h2]使用约束

为保证MCP Server正常启动，需要安装npx和uvx，可在配置MCP工具时在Node (npx) Path和Python (uvx) Path中添加。
 

- npx：依赖于Node.js，建议使用Node.js的LTS版本。

- uvx：基于Python的快速执行工具，建议安装Python 3.9 以上的版本。

 
 
[]()[]()
#### 操作步骤


- 点击界面右上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/_1jLgxzBTJKkRzaheN_Nhw/zh-cn_image_0000002792862816.png)按钮，或者点击界面右上方Settings![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/jNp8HfLjTTihyZC8CvF73w/zh-cn_image_0000002792862812.png)按钮，选择MCP，进入配置页面。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/6q2W8V48R32fxhSCf4wxdg/zh-cn_image_0000002821822725.png)
 



- 添加MCP工具。点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/g3FPNq1BQQuz5Rv2IvmNdw/zh-cn_image_0000002821742717.png)按钮或Add Manually手动添加，点击MCP Market或Add from MCP Market从MCP Market添加。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/_vSQ5V9mQzOk8pj61W3zyg/zh-cn_image_0000002821742725.png)
 

- 手动添加：在编辑框中填写MCP工具的配置信息，填写完成后点击Add。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/DumvBVG6TV6sg00inLAFwQ/note_3.0-zh-cn.png) 

MCP Server支持三种通信方式：Stdio、Server-Sent Events (SSE) 和Streamable HTTP。
 
Stdio方式支持配置cmd、args和env字段，SSE和Streamable HTTP方式支持配置url字段。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/LX-uZNJoQlGKKEhmvoaGQg/zh-cn_image_0000002821742727.png)
 

- 从MCP Market添加：在搜索框中搜索目标MCP工具，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/WtQyZOjGQ2KRRzPH5RxYaQ/zh-cn_image_0000002792862820.png)按钮添加。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/sta5TvWiRGScF7B7OMvLAA/zh-cn_image_0000002821742719.png)
 

 



- 在MCP Tools列表中，展示所有MCP工具信息，包括名称、连接状态、启用状态。同时，将鼠标悬浮在工具上会显示三个操作按钮：刷新、编辑和删除，方便开发者管理工具。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/L3sVGJ2mT9ucUS4jQ647IQ/zh-cn_image_0000002793022788.png)

- 名称：MCP工具名称，如time。

- 连接状态：工具连接状态，包括“成功”、“失败”和“连接中”三种状态。

- 启用状态：工具是否已启用。
