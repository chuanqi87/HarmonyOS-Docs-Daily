[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-plugin)

[]()[]()  
# 获取ASCF开发工具
 
 
[]()[]()
#### 在DevEco Studio中使用

  
[]()[]()
#### [h2]获取方式


- 
[]()[]()单击[链接下载](https://developer.huawei.com/consumer/cn/download/)，下载ASCF Plugin。
  

- 
[]()[]()在DevEco Studio中，手动安装插件。
  
在DevEco Studio顶部菜单栏中选择“File > Setting”。在打开的设置框中，选择“Plugins”。在“Plugins”页签中，点击“顶部的齿轮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/SXME5Q1dRAuByaojbtKtcA/zh-cn_image_0000002835582827.png) > Install Plugin from Disk... ”，将插件手动安装到DevEco Studio中。
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/ZiO1hCoZT2eE2L5Sg0yBfg/caution_3.0-zh-cn.png) 
 
请直接安装下载的zip文件，不要解压后安装。MacOS用户如果使用Safari浏览器下载，请关闭自动解压缩功能。
  

  

 
ASCF框架版本发布的新增特性及变更说明请查阅[版本变更说明](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/release-note-ascf-runtime)。
 
  
[]()[]()
#### [h2]自动升级ASCF Plugin

ASCF Plugin新版本发布后，支持自动检查版本并提示升级，请确保能够正常访问互联网。
 
  
[]()[]()
#### [h2]升级已有项目的ASCF运行时版本

修改entry/oh-package.json5中的"@atomicservice/ascfapi": "^1.0.0"为最新的已发布ohpm中的@atomicservice/ascfapi版本。
 
  
[]()[]()
#### [h2]升级已有项目的ASCF Toolkit版本

场景1：当前为1.0.1版本，升级到1.0.2版本：
 
请手动修改hvigor/hvigor-config.json5的dependencies设置为"@atomicservice/ascf-toolkit-hvigor-plugin": "~1.0.2"。
 
场景2：在beta版本阶段，当前为1.0.1版本，升级到1.0.1-beta.1版本：
 
请手动修改hvigor/hvigor-config.json5的dependencies设置为"@atomicservice/ascf-toolkit-hvigor-plugin": "~1.0.1-beta.1"。
 
  
[]()[]()
#### 在VS Code中使用

  
[]()[]()
#### [h2]获取方式

在VSCode中，点击“扩展”，在应用商店搜索“ASCF Assistant”并选择安装。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/OBPh5WrZQf2NOZ7VSqnqCA/zh-cn_image_0000002807143182.png)
 
在侧边栏出现元服务图标![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/3wpJMKlSTL2sQ_EomGyFQw/zh-cn_image_0000002807303116.png)即安装成功。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/gJEU4ZJXQ2-VSHX6shgwrw/zh-cn_image_0000002835422847.png)
 
  
[]()[]()
#### [h2]支持的设备
 


 | 平台  | OS版本  | SDK版本  | ASCF工具链版本  | 快应用加载器版本 
  
 | HarmonyOS  | HarmonyOS 4及以下  | HMSCore 6.11.0.300及以上  | 1.0.15及以上  | 16.0.1及以上 
 
 | HarmonyOS  | HarmonyOS 5.0及以上  | ASCF 1.0.0及以上  | 1.0.0及以上  | 不涉及 
  
 
 
在HarmonyOS 4及以下设备中需要使用快应用加载器调试运行。使用ASCF开发助手运行会自动安装快应用加载器，也可以[手动下载快应用加载器](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-quickapp-loader-manual-installation)安装。
 
使用华为快应用加载器调试快应用的方法参见[华为快应用加载器使用指导](https://developer.huawei.com/consumer/cn/doc/quickApp-Guides/quickapp-loader-user-guide-0000001115925960)。
 
快应用加载器安装后，支持手动加载元服务app包运行。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/EY63Zy2RSZWHHkeRLdRDmQ/zh-cn_image_0000002835582829.png)
 
支持关闭管控规则，临时放通域名管控和敏感权限管控，方便本地调试，通过“进入快应用加载器 >右上角![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/JuI4nvWiTICLrtSUD_S2lw/zh-cn_image_0000002807143184.jpg) > 设置 > 豁免管控”选择开启后关闭管控规则 。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/EWzusuNISxG1gIitLqJXYg/zh-cn_image_0000002807303118.png)
 
 
 
 
 
- [ASCF Toolkit（CLI工具）](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/run-ascf-cli)
 
 
- [ASCF插件](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-plugins)
 
 
- [使用HarmonyOS开发助手开发](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/harmony_bot_ascf_docs)
