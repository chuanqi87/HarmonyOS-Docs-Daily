[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/intents-skill-all-rec-dp-self-validation-decorator)

[]()[]()  
# 装饰器接入方式自测试方案
 

从6.0.0(20)开始，Intents Kit向开发者提供意图调用调试能力。开发者完成代码开发之后，功能正式上架应用市场前，可以在HarmonyOS 5及以上的设备上面进行自验证，调试分为两个步骤：环境准备和联调验证。
  
[]()[]()
#### 环境准备


- 
进入意图注册配置入口。
  

- 
登录[华为开发者联盟](https://developer.huawei.com/consumer/cn/) ，选择“管理中心 > 生态服务 > 智慧服务 > 小艺开放平台”，在管理中心找到小艺开放平台。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/9hWCwf0bT3KV6j58yvY9jg/zh-cn_image_0000002821838371.png)
  

- 
点击“立即体验”按钮，进入项目管理页面。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/2OW38W_iR-O_3lc19NRTIg/zh-cn_image_0000002821758373.png)
  

- 
在资源库中点击“意图框架”页签，即可到达意图注册配置操作入口。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/SPzPY5S3Rx6D8TBxjQW2sQ/zh-cn_image_0000002793038436.png)
  

  

- 
点击“注册意图”，新增意图集。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/qBnEFvTTRqSn3oNkXPOVgg/zh-cn_image_0000002792878466.png)
  

- 
填写意图注册信息，点击“创建”。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/31gTserzT8K2fXJy65r-Dg/zh-cn_image_0000002821838373.png)
   


 | 名称  | 描述 
  
 | 意图注册协议类型  | 选择意图标准协议。 
 
 | 意图集（插件）名称  | 需唯一标识。 
 
 | 分类  | 开发者根据自定义意图选择对应垂域。 
  
 
  

- 
编辑意图集基本信息并保存。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/VrpreETyTbemOs74wOQprw/zh-cn_image_0000002821758375.png)
   


 | 名称  | 描述 
  
 | 意图注册名称  | 填写应用名称。 
 
 | APP名称  | 填写应用名称。 
 
 | 关联APP  | 选择需要进行测试的应用。 
 
 | 支持的设备类型  | 选择手机、平板、PC。 
 
 | 版本号  | 开发者自定义，仅支持正整数。 
 
 | 版本描述  | 开发者自定义，该内容不对外展示。 
 
 | 图标  | 
尺寸：72px*72px（1:1）
 
格式：png、jpg、jpeg
 
样式要求：方角、不透明背景
  
  
 
  

  

- 
添加意图。
  

- 
切换至意图页签，点击“添加”，进行添加意图。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/qINX0E-4Qwm4pPc6ePLcVA/zh-cn_image_0000002793038438.png)
  

- 
选择自定义意图并填入意图信息（根据接入方案进行填入），填写完成后点击“确定”。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/RkVFc3teSPSkIMPO33jqyA/zh-cn_image_0000002792878468.png)
  

- 
展开已创建的意图，新增自定义意图输入参数和自定义意图输出参数，新增完毕后点击“保存”。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/EThKSUw8RiO_NbpNbpPYjg/zh-cn_image_0000002821838375.png)
  

  

- 
（可选）新增/批量导入意图使用样本，用于提升模型对意图识别的准确率。
  
```screen
![decorator-test-11](figures/decorator-test-11.png)
```
  

- 
添加账号至真机测试用户组。
  

- 
切换至测试页签，点击“编辑用户组”。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/59GRLtgzRm2oc8THA161Yg/zh-cn_image_0000002821758377.png)
  

- 
点击“新增用户组”，填写用户组名称，填写完成后点击“确定”。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/LoH2DN-dQ5enktpNIFrXFg/zh-cn_image_0000002793038440.png)
  

- 
选择已新增好的用户组，点击“管理用户”进入。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/cxQ6NGAkTdWAJbiyt20Hkg/zh-cn_image_0000002792878470.png)
  

- 
点击“邀请用户”，填写测试用户的账号信息，账号类型支持选址邮箱或手机号码，填入后点击“确定”（测试用户须为该项目团队下的成员）。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/TJTqkF5HR5O9CW0D30wSCg/zh-cn_image_0000002821838377.png)
  

- 
返回测试页签，选择所创建的真机测试用户组进行保存，点击开始测试准备，开发者即可通过HarmonyOS 6.0.0(20)版本及以上的设备在小艺进行端到端测试。
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/2AeLCXPMS82XcKsRLScEaQ/zh-cn_image_0000002821758379.png)
  

  

 
  
[]()[]()
#### 联调验证


- 
开发者需确认调试设备系统版本为HarmonyOS 6.0.0(20)及以上。
  

- 
在调试设备上登录已添加真机测试用户组的华为账号。
  

- 
检查小艺App是否为应用市场最新版本（需升级至最新版）。
  

- 
长按电源键/语音唤起小艺，输入测试语料，验证是否能正常打开应用内页面并传递参数。
