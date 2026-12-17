[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-agent-model)

[]()[]()  
# 模型（Model）配置
 

CodeGenie支持通过Gemini-API和OpenAI-API协议接入第三方模型，为自定义Agent提供多样化的模型选择。
 
从DevEco Studio 6.0.1 Beta1开始，CodeGenie支持通过OpenAI-API协议接入第三方模型。
 
从DevEco Studio 6.0.2 Beta1开始，CodeGenie支持通过Gemini-API协议接入第三方模型，以及新增Built-in Models内置模型。
 
从DevEco Studio 6.0.2 Release（6.0.2.646）开始， 支持通过服务提供商接入三方模型，URL接入时支持使用Ollama协议的三方模型。
 
[]()[]()
#### 操作步骤


- 点击界面右上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/qt6t_fhbSYWmoIGYah7ceg/zh-cn_image_0000002792863202.png)按钮，或者点击界面右上方Settings![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/oMaYPDJpRN-ApnnF3yywpQ/zh-cn_image_0000002792863214.png)按钮，选择Model，进入配置页面。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/TNzK8RAjS9OpAvUQAAE5ig/zh-cn_image_0000002792863208.png)
 



- 点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/bIIiwAW6T8qaFB6gntNhzQ/zh-cn_image_0000002821743123.png)按钮添加模型，当前支持通过Service Provider（服务提供商）和URL两种方式添加，推荐使用Service Provider方式。



- 通过服务提供商添加。CodeGenie已预置主流模型服务商的配置信息，填写API Key即可快速接入。
填写Name、Provider、API Key、Model字段后，点击Add，校验成功后模型将被添加到列表中。

- Name：模型名称。

- Provider：模型的提供商，可选项包括OpenAI、Gemini、DeepSeek、Alibaba Cloud、Z.ai。

- API Key：模型的访问密钥，在提供商网站申请。

- Model：模型的标识。

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/U31ceOayQoqVECzIbL8OJA/zh-cn_image_0000002821743115.png)
 
不同Service Provider的API Key和支持的模型如下：
  


 | 
Provider
   | 
API Key获取地址
   | 
Model示例
  
  
 | 
OpenAI
   | 
https://platform.openai.com/api-keys
   | 
gpt-5.3-codex、gpt-5.4、gpt-5.5、gpt-5.6
  
 
 | 
Gemini
   | 
https://aistudio.google.com/apikey
   | 
gemini-3-pro-preview、gemini-3-flash-preview、gemini-3-pro-image-preview
  
 
 | 
DeepSeek
   | 
https://platform.deepseek.com
   | 
deepseek-v4-pro
  
 
 | 
Alibaba Cloud
   | 
https://dashscope.console.aliyun.com
   | 
qwen3-coder-plus
  
 
 | 
Z.ai
   | 
https://open.bigmodel.cn
   | 
glm-5
  
  
 
 

 

- 通过URL添加。
填写Name、Protocol、Url、API Key、Model字段后，点击Add，校验成功后模型将被添加到列表中。

- Name：模型名称。

- Url：模型的访问地址。

- Protocol：模型的协议，可选项包括OpenAI、Gemini、Ollama。

- API Key：模型的访问密钥，在提供商网站申请。

- Model：模型的标识。

 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/C_IXwlYiRvCGW9eFeMAunA/zh-cn_image_0000002792863206.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/gDvu_7_uTuygUZDnwjT2OA/note_3.0-zh-cn.png) 

配置说明、URL配置示例等内容请参考[通过URL添加模型](#section1684210554158)。
 

 

 



- 在All Models下展示所有添加成功的模型，Built-in Models为内置模型，Custom Models为三方模型（自定义模型）。将鼠标悬浮在三方模型上会显示两个操作按钮：编辑、删除，方便开发者管理三方模型。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/rtNoCE2MS0uhsvduJDnqQA/zh-cn_image_0000002821743117.png)
 



 
 
[]()[]()
#### 附录

 
[]()[]()
#### [h2]通过URL添加模型

约束与限制
 

- 暂不支持开启深度思考（Deep Thinking）功能和多模态图片处理功能。

 
配置说明
 

- 代理配置：为了避免代理问题造成的请求超时，将内网模型服务域名添加到[HTTP代理的No proxy for](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-environment-config#section10369436568)中。

- URL：填写URL时，若URL中包含"/chat/completions"后缀，请删除该部分，CodeGenie在请求时会自动拼接。示例如下：

- 原URL： https://api.deepseek.com/chat/completions

- 填写为： https://api.deepseek.com

 

- API Key：填写模型的访问密钥时不需要添加"Bearer"前缀。示例如下：

- 原API Key：Bearer sk-f9e98c******8

- 填写为：sk-f9e98c******8

 

 
配置示例
 

- 添加本地Ollama部署的模型
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/P7pmgT5yR223_xGLNH74YQ/zh-cn_image_0000002792863210.png)
 

 

- 添加DeepSeek模型（OpenAI协议）
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/sLrpT6k7S9SlIaR6dkNslw/zh-cn_image_0000002821743121.png)
