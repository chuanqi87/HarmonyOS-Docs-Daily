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
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/m9wO7QUBTOycHkyhApdJgg/zh-cn_image_0000002834386271.png)
      
      
-        
切换至正确的项目，在项目下的应用列表中选择需要申请优先通知权益的应用。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/Fyt8Ki3YT5iQjAr12vwBYQ/zh-cn_image_0000002805986584.png)
      
      
-        
进入“开放能力管理”页面，点击“优先通知”的“申请”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/4KXwfg59SZ2YviZflSmUsg/zh-cn_image_0000002834466267.png)
      
      
-        
在应用类型和业务场景满足后，开发者可参考“申请规则”中的要求，提供申请必须的相关功能示意图，完成声明确认勾选，然后点击“提交”按钮。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/pjsnzZkrRPCzOp8qjRUong/zh-cn_image_0000002806146514.png)
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/N1x-1q0xRyerlSDDOzsFXA/zh-cn_image_0000002834386273.png)
      
      
-        
开发者可通过互动中心的“服务申请”消息获取优先通知权益申请结果。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/8Qzc5WdRQ76Zefx9_8TnFQ/zh-cn_image_0000002805986586.png)
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/QiuhMP0NQWiwCP-XIMj84Q/zh-cn_image_0000002834466269.png)
      
      
-        
通知优先通知权益申请通过后，须在“开发者管理”页签下左侧树形菜单的“ID、证书和Profile"->“Profile”菜单，点击“添加”重新生成Profile文件，并下载Profile文件到本地，然后在“[发布应用](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-publish-app)”时，须将该Profile打包到应用包中。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/wMkOVn-ATtyvcuyuCsXZsA/zh-cn_image_0000002806146516.png)
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/LwmC5qS2Qu-cTOC6c0_HNg/zh-cn_image_0000002834386275.png)
