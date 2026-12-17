[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-plugin-models)

[]()[]()  
# 配置Models
 

DevEco Code支持通过服务提供商添加和手动添加第三方模型，为自定义Agent提供多样化的模型选择。
 
[]()[]()
#### 操作步骤


- 可通过如下三种方式进入配置页面：



- 点击菜单栏File > Settings > AI > Models（鸿蒙电脑版DevEco Code为File > Settings > Extensions > AI > Deveco Code Setting > Models）。

- 点击DevEco Code界面的Menu中的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/pWXiAIMrSsi9V7agNzgYnw/zh-cn_image_0000002793023270.png)Models卡片。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/q5wp3CReQPuPXzVzR4HjgQ/zh-cn_image_0000002821823215.png)
 

- 在输入框的模型下拉框中点击Add model。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/xmx2pK45Q-GXzw4qEWtZTw/zh-cn_image_0000002792863308.png)
 

 



- 进入配置页面后，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/4ir0u9WiToKxOMeug79X4A/zh-cn_image_0000002821823217.png)/Add Model添加模型，支持通过服务提供商添加和手动添加。



- 通过服务提供商添加。DevEco Code已预置主流模型服务提供商的配置信息，选择服务提供商，填写对应API Key，选择要对接的模型，点击Confirm即可快速接入。

- Provider：必填，服务提供商名称。

- API Key：必填，模型的访问密钥，在服务提供商网站申请。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/mCg5DA4OSzWnjUB5yYLWQg/zh-cn_image_0000002821823213.png)
 

 

- 手动添加。填写Provider Name、URL、Protocol、API Key、model-id、model-name后，点击Confirm，模型将被添加到列表中。同时，点击Add Model可添加多个model-id和model-name。

- Provider Name：必填，服务提供商名称。

- URL：必填，模型的访问地址。

- Protocol：必填，模型的协议，协议类型包括：OpenAI Compatible、OpenAI、Anthropic。

- API Key：选填，模型的访问密钥，在提供商网站申请。

- model-id：必填，模型ID。

- model-name：选填，模型名称。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/bVRNcyU6Sl2fYbTwTIZ_xg/zh-cn_image_0000002793023266.png)
 

 



- 在模型设置页展示添加成功的所有服务提供商和模型，服务提供商名称为DevEco Code的模型列表是内置模型，当前内置模型为GLM-5.1和GLM-5.3。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/__iK8OsoTESFuPEJG5UYaw/zh-cn_image_0000002793023268.png)
 



- 对添加的模型进行编辑或删除。



- 对于通过服务商添加的模型，将鼠标悬浮或者点击服务提供商时，会显示删除按钮。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/YtT2n2s0Q8CaEey9qlLFtQ/zh-cn_image_0000002792863296.png)
 
同时，点击Add model进入配置界面后，支持通过Reset重置API Key，方便开发者管理。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/iUvOUZQyT16T4EyIv6HYVQ/zh-cn_image_0000002793023264.png)
 

- 对于手动添加的模型，将鼠标悬浮或者点击服务提供商和模型时，会显示编辑、删除操作按钮，支持编辑或删除服务提供商和模型，方便开发者管理。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/EG9_IO9iSci_AKmcesiHOw/zh-cn_image_0000002792863298.png)
 

 



- 添加完成后返回DevEco Code，在输入框的模型下拉框中选择已配置的模型，进行问答。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/fq0svJ2sQha1DAr0sylzNA/zh-cn_image_0000002821823211.png)
