[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-apply)

[]()[]()  
# 申请运动健康服务
 

申请运动健康服务前，请先参考[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)，确认开发环境并完成[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)、[添加公钥指纹](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview#条件必选添加公钥指纹)等基本准备工作，再继续进行以下开发活动。
 

- 
登录[HarmonyOS开发者中心](https://developer.huawei.com/consumer/cn/hdc-console#/)，进入“开发者管理 > ID、证书和Profile > APP ID > 开放能力管理”页面，在应用列表下选择需要申请的应用。
  

- 
点击运动健康服务对应的管理。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/3WvjgIIoQcm0wTGCj4Bd3A/zh-cn_image_0000002810524882.png)
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/p3wc7FF5SZaU3jHBs-nRrA/note_3.0-zh-cn.png) 
 

- 暂不支持团队账号下的成员账号独立使用运动健康开发服务，详情请参见[团队账号](https://developer.huawei.com/consumer/cn/doc/start/team-account-guides-0000001053785552)。

  

  

- 
单击申请Health Service Kit服务，同意协议后，进入数据权限申请页面。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/iq6uHG4YSgqL9uiaavyhug/zh-cn_image_0000002838484815.png)
  

- 
产品类型选择HarmonyOS应用，并填写申请信息，勾选产品必需申请的数据权限。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/aRXWqhIaSBGJK9wvS7at3Q/note_3.0-zh-cn.png) 
 

- 
添加运动健康服务时，遵循权限最小化原则。数据访问权限应与业务相符，不可申请超出业务范围或者暂不使用的权限。
  

- 
在应用或服务发布后，华为会对权限使用情况进行不定期抽查，抽查形式包括但不限于对已发布的应用进行抽样检查、对API调用情况进行监控、派遣专员核查等。您可以通过在申请运动健康服务前签署的合作协议，了解核查标准以及核查后的处理方式。
  

- 
数据类型对应的OAuth权限请参见[权限说明](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-permission-description)。
  

  

  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/_yunZUoyRsex7V--xbCspw/zh-cn_image_0000002810364888.png)
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/AHuZqQc2TZiEHvAG9-geoQ/zh-cn_image_0000002838524787.png)
  

- 
为保障用户隐私和数据安全，运动健康服务需要开发者反馈相关材料和信息，以确保应用向用户请求数据权限是合理的。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/54FI-JLdTzWu_Sl9WZa6BQ/note_3.0-zh-cn.png) 
 
请在提交材料前先阅读[申请运动健康被驳回的常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-faqs#申请运动健康被驳回的常见问题)，以避免在您的申请材料中出现同类问题。
  

  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/2ZCr5HFKTDa5WMnzjvTySg/zh-cn_image_0000002810524884.png)
  

- 
申请开通测试权限。
  
您提交的申请需要经过人工审核，审核周期约10个工作日，请耐心等待，审批结果将以短信和邮件的形式通知您。
  

- 
如果提交的材料不满足要求，审批将不能通过，请您根据短信或邮件通知中的驳回原因进行修改并重新提交。重新提交的审核周期约为10个工作日，如有其他疑问，请通过[智能客服](https://developer.huawei.com/consumer/cn/customerService/#/bot-dev-top/faq-top/faq-talk-top)反馈。
  

- 
如果审批通过，即可进入“已开通测试权限”阶段，应用可调用相应的接口获取运动健康服务数据进行测试开发。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/8BuCB2o8R6GRYxcj8mL_0w/note_3.0-zh-cn.png) 
 

- 
首次申请开通测试权限后权限将及时生效，若业务范围发生变动，修改权限并重新提交申请，请修改测试权限1小时后进行测试验证。
  

- 
当前审核通过仅以开发测试为目的，测试阶段有用户数量的限制，仅前100位用户可使用您申请应用中的华为运动健康服务。为解除用户数量的限制，请在应用完成开发测试验证后提交验证申请，具体请参见[申请验证获取正式权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-verification)提交验证申请。
  

- 
测试权限开通后，请于一年内完成[申请验证获取正式权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-verification)操作，否则平台将关闭您已开通的测试权限。
  

  

  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/7-Abr3tYQkWDF5R09AdtDg/zh-cn_image_0000002838484817.png)
  
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/sAnygBAfQzuaxiEe5D2-zA/zh-cn_image_0000002810364890.png)
  

  

- 
权限管理。
  

 
 若您的业务范围发生变动，需要修改相应的数据权限，您可以单击“管理”更新权限再次提交申请。
 
 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/nSLcF-a1SoiqfpkEKmVjHA/zh-cn_image_0000002838524789.png)
