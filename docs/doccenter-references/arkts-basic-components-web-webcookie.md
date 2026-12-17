[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-webcookie)

[]()[]()  
# Class (WebCookie)
 

通过WebCookie可以控制Web组件中的cookie的各种行为，其中每个应用中的所有Web组件共享一个WebCookie。通过controller方法中的getCookieManager方法可以获取WebCookie对象，进行后续的cookie管理操作。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/Wfi_e4_hRZGqjNv43XrBbA/note_3.0-zh-cn.png) 
 

- 
该组件从API version 8开始支持。后续版本如有新增内容，则采用上角标单独标记该内容的起始版本。
  

- 
本Class从API version 8开始支持。
  

- 
从API version 8开始支持，从API version 23开始不再维护，建议使用[WebCookieManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-webcookiemanager)代替。
  

- 
示例效果请以真机运行为准。
  

  

  
[]()[]()
#### constructor(deprecated)

constructor()
 
WebCookie的构造函数。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/qAJoaEkrRCW9k_jpwWiOZA/note_3.0-zh-cn.png) 
 
从API version 8开始支持，从API version 23开始废弃。且不再提供新的接口作为替代。
  

 
系统能力： SystemCapability.Web.Webview.Core
 
  
[]()[]()
#### setCookie(deprecated)

setCookie()
 
设置cookie，该方法为同步方法。设置成功返回true，否则返回false。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/HCSpr92uThqOlc8mbshsHQ/note_3.0-zh-cn.png) 
 
从API version 8开始支持，从API version 9开始废弃，建议使用[setCookie](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-webcookiemanager#setcookiedeprecated)代替。
  

 
系统能力： SystemCapability.Web.Webview.Core
 
  
[]()[]()
#### saveCookie(deprecated)

saveCookie()
 
将当前存在内存中的cookie同步到磁盘中，该方法为同步方法。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/J8iG_T_tTEegDUw6wBuusw/note_3.0-zh-cn.png) 
 
从API version 8开始支持，从API version 9开始废弃，建议使用[saveCookieAsync9+](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-webcookiemanager#savecookieasync)代替。
  

 
系统能力： SystemCapability.Web.Webview.Core
