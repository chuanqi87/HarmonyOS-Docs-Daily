[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-faq-dev-fa-card-0000002458772641)

[]()[]()  
# 快游戏服务卡片
 

[]()[]()
#### 如何查看华为手机的HarmonyOS版本号？


- 打开手机设备的“开发者模式”，并连接手机与电脑，在终端输入命令行查看手机设备的序列号。若显示设备序列号，表示您已成功连接手机设备。
```screen
// 查看手机设备序列号
adb devices

// 显示手机设备序列号，表示您已成功连接手机设备
List of devices attached
D5F0218428017954     device
```
 

- 继续在终端输入命令行。
```screen
adb shell getprop hw_sc.build.os.apiversion
```
 
若查询结果为6及以上，则对应HarmonyOS 2.0及以上。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/EOGzZbNHTY6Ay3lr6rxcyA/zh-cn_image_0000002458773873.png)
 

 
 
[]()[]()
#### 运行样例工程需安装API Version 6下哪几种语言和工具？


- 在DevEco Studio顶部菜单栏中选择“File > Settings”。

- 在弹出的窗口中点击“HarmonyOS SDK”，在窗口右侧请勾选“API Version 6”下的“Java”、“JS”、“Toolchains”后，点击右下角的“OK”即可安装所选语言和工具。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/iLBIRlw_QkOrbH7Y6mB2Ug/zh-cn_image_0000002425135158.png)
 

 
 
[]()[]()
#### HarmonyOS 3.0 Mate50手机调试方式

因HarmonyOS 3.0 Mate50手机没有服务中心，仅有负一屏，安装Hap调试包后无法找到快游戏的服务卡片入口。此时，您需在config.json配置文件将installationFree参数值临时修改为“false”，Hap调试包安装至真机设备后会在手机桌面出现有一个应用图标，您可以：
 

- 点击应用图标验证相关功能。

- 上滑应用图标出现快游戏的服务卡片后，再验证相关功能。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/7YT343SkRLiqeJEEamE8CQ/caution_3.0-zh-cn.png) 

installationFree参数值决定了安装在手机设备后的应用形态：
 

- installationFree=“false”，安装后为传统的HarmonyOS应用。

- installationFree=“true”，安装后为免安装的元服务。

 
修改installationFree参数值为“false”仅为临时调试使用，但构建发布APP正式包前一定要修改为“true”，否则会导致上架失败。
 

 
 
[]()[]()
#### 在HarmonyOS 开发者中心上传软件包时出现1010错误码

问题定位
 
在HarmonyOS 开发者中心上传元服务软件包时出现1010错误码，出现此错误码表示您上传了错误类型的软件包。软件包类型由installationFree参数值决定：
 

- installationFree为false表示软件包类型是传统的HarmonyOS应用。

- installationFree为true表示软件包类型是免安装的元服务。

 
解决方案
 
请全局查看代码中的installationFree参数值是否为true。若您在调试阶段将installationFree临时修改为false，请在正式上架之前修改回true。
