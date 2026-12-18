[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/priority-notification-permission-guidelines)

[]()[]()   
# 申请优先通知权益
   
    
当用户终端收到携带[priorityNotificationType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-notification-notificationrequest)字段的通知消息时，系统会将其识别为优先通知并优先显示。
    
申请优先通知权益存在以下限制：
    
1）该优先通知消息仅对商务类、社交通讯类应用开放。
    
2）应用内需具备重要联系人、@我、加急消息提醒功能，且申请后仅在上述场景中使用该能力，申请时需提供相应功能截图/示意图。
    
3）重要联系人场景需同时接入跳转应用内“重要联系人列表”能力。详情请参考[应用链接说明](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-uri-config)，[linkFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-uri-config#linkfeature标签说明)字段使用PrimaryContactMgmt即可。
    
说明：优先通知权益仅允许在审核通过的场景中使用，如果申请权限后使用的功能和场景超出申请的范围，则属于违规，平台将禁用应用的优先通知权益。
    
     []()[]()     
#### 申请步骤
     
      
-        
登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html)，选择“应用管理”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/-ipg0a-oQNSpfa9muhVZ3Q/zh-cn_image_0000002810365052.png)
      
      
-        
切换至正确的项目，在项目下的应用列表中选择需要申请优先通知权益的应用。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/ZIHna7iaRvWNuBh8IizP6g/zh-cn_image_0000002838524951.png)
      
      
-        
进入“开放能力管理”页面，点击“优先通知”的“申请”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/nOUunPGvRx635Lx88LZt-A/zh-cn_image_0000002810525048.png)
      
      
-        
在应用类型和业务场景满足后，开发者可参考“申请规则”中的要求，提供申请必须的相关功能示意图，完成声明确认勾选，然后点击“提交”按钮。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/GND-87R1RJCAc8OpA4CNmw/zh-cn_image_0000002838484981.png)
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/uMVYJuIXQX6eUL0akMYddg/zh-cn_image_0000002810365054.png)
      
      
-        
开发者可通过互动中心的“服务申请”消息获取优先通知权益申请结果。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/HbuVUPVBRCq1PBTtTz6CYg/zh-cn_image_0000002838524953.png)
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/ScSD1MdARACxva-CrZX8dg/zh-cn_image_0000002810525050.png)
      
      
-        
通知优先通知权益申请通过后，须在“开发者管理”页签下左侧树形菜单的“ID、证书和Profile"->“Profile”菜单，点击“添加”重新生成Profile文件，并下载Profile文件到本地，然后在“[发布应用](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-publish-app)”时，须将该Profile打包到应用包中。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/PpiFh3gDSsq0E4K5ryjX-A/zh-cn_image_0000002838484983.png)
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/ZPH4ZIIMRA2GXVLw7zU8Mw/zh-cn_image_0000002810365056.png)
