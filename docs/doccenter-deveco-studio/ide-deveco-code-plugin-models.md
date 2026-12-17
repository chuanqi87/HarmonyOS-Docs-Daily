[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-plugin-models)

[]()[]()  
# 配置Models
 

DevEco Code支持通过服务提供商添加和手动添加第三方模型，为自定义Agent提供多样化的模型选择。
 
[]()[]()
#### 操作步骤


- 可通过如下三种方式进入配置页面：



- 点击菜单栏File > Settings > AI > Models（鸿蒙电脑版DevEco Code为File > Settings > Extensions > AI > Deveco Code Setting > Models）。

- 点击DevEco Code界面的Menu中的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/BPb8ftXFQcSQsPiAipuqBA/zh-cn_image_0000002808766641.png)Models卡片。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/JKQwf7ftQBe0_NyK-gKUAw/zh-cn_image_0000002808766643.png)
 

- 在输入框的模型下拉框中点击Add model。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/qFvJ2rlvRhGvdFu1XKvMow/zh-cn_image_0000002808766645.png)
 

 



- 进入配置页面后，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/hUYJf9ynT6u1cF0GO288Jg/zh-cn_image_0000002808886721.png)添加模型，支持通过服务提供商添加和手动添加。



- 通过服务提供商添加。DevEco Code已预置主流模型服务提供商的配置信息，选择服务提供商，填写对应API Key，选择要对接的模型，点击Confirm即可快速接入。

- Provider：必填，服务提供商名称。

- API Key：必填，模型的访问密钥，在服务提供商网站申请。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/4rnkQZ84SR-pFyponQx3Dw/zh-cn_image_0000002808886725.png)
 

 

- 手动添加。填写Provider Name、URL、Protocol、API Key、model-id、model-name后，点击Confirm，模型将被添加到列表中。同时，点击Add Model可添加多个model-id和model-name。

- Provider Name：必填，服务提供商名称。

- URL：必填，模型的访问地址。

- Protocol：必填，模型的协议，协议类型包括：OpenAI Compatible、OpenAI、Anthropic。

- API Key：选填，模型的访问密钥，在提供商网站申请。

- model-id：必填，模型ID。

- model-name：选填，模型名称。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/OpiFTmFtQdCUmaBPYDSz6Q/zh-cn_image_0000002808886729.png)
 

 



- 在模型设置页展示添加成功的所有服务提供商和模型，服务提供商名称为DevEco Code的模型列表是内置模型，当前内置模型为GLM-5.1和GLM-5.3。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/61A6sj1kQKGt-5ECMoxLrQ/zh-cn_image_0000002808766647.png)
 



- 对添加的模型进行编辑或删除。



- 对于通过服务商添加的模型，将鼠标悬浮或者点击服务提供商时，会显示删除按钮。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/4iUqKk-SQPC2kMXvfOCw3Q/zh-cn_image_0000002808886723.png)
 
同时，点击Add model进入配置界面后，支持通过Reset重置API Key，方便开发者管理。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/uFDUoRBnTfC1UzglF6ZVNA/zh-cn_image_0000002808886727.png)
 

- 对于手动添加的模型，将鼠标悬浮或者点击服务提供商和模型时，会显示编辑、删除操作按钮，支持编辑或删除服务提供商和模型，方便开发者管理。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/Dd2cZe42R7Oz-bn3OWnNzg/zh-cn_image_0000002779567058.png)
 

 



- 添加完成后返回DevEco Code，在输入框的模型下拉框中选择已配置的模型，进行问答。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/OEJDOZdxTwOvotH8JBxVaw/zh-cn_image_0000002808766649.png)
