[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-run-device)

[]()[]()  
# 使用本地真机运行应用
 

鸿蒙电脑DevEco Studio允许开发者连接本地真机运行HarmonyOS应用/元服务，可以采用USB连接方式或者无线连接方式。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/O0S9l_33TTeTupCe9x9U2w/note_3.0-zh-cn.png) 

Wearable设备仅支持无线连接方式（Lite Wearable设备不支持）。
 

 
[]()[]()
#### 前提条件


- 在真机设备上查看设置 > 系统中开发者选项是否存在，如果不存在，可在设置 > 具体的设备名称中，连续七次单击软件版本，直到提示“开启开发者选项”，点击确认开启后输入PIN码（如果已设置），设备将自动重启，请等待设备完成重启。

- 
2in1设备需要确保关闭反向超级快充模式，在该模式下不支持通过USB调试设备。在2in1设备的通知中心查看提示并关闭。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/hLpjCTPhQByXgr85w7V3PA/zh-cn_image_0000002820681163.png)
 

- 在设备运行应用/元服务需要根据[配置调试签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-signing)章节，提前对应用/元服务进行签名。

 
 
[]()[]()
#### 使用USB连接方式


- 使用USB方式，将真机设备与2in1设备进行连接。

- 在设置 > 系统 > 开发者选项中，打开USB调试开关（确保设备已连接USB）。

- 在真机设备中会弹出“允许USB调试”的弹框，单击允许。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/TaKw5diyTwKEXbr4uLCb5Q/zh-cn_image_0000002820681161.png)
 

- 在界面上方选择模块后，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/tDUzjKYhTyGoUsH0vE7r3g/zh-cn_image_0000002791841226.png)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/51wPh-PrRIG2TrPy4Mmu1g/zh-cn_image_0000002820721161.png)
 

- DevEco Studio启动HAP的编译构建和安装。安装成功后，设备会自动运行安装的HarmonyOS应用/元服务。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/OTpJ5U0FQZGT3skjwVciJg/note_3.0-zh-cn.png) 

如果DevEco Studio无法识别到已连接的设备，可参考[真机设备识别常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/app-debugging-faq-0012)。
 

 
 
[]()[]()
#### 使用无线连接方式


- 将真机设备和PC连接到同一WLAN网络。

- 在设置 > 系统 > 开发者选项中，打开无线调试或通过WLAN调试（Wearable设备）开关，并获取设备端的IP地址和端口号。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/Ymk2DdDeR8mUJRuzzcNGYA/zh-cn_image_0000002791841228.png)
 



- 连接设备，有两种方式。



- 通过DevEco Studio连接。
在设备下拉列表单击无线连接，按照IP:port格式输入设备的IP地址和端口号，单击连接按钮连接设备，连接成功后会显示在列表中，默认开启屏幕常亮。
 
开启屏幕常亮后，DevEco Studio会持续向设备发送亮屏指令，使设备屏幕常亮。即使手动将设备锁屏，屏幕也会自动亮起，这是DevEco Studio为保持屏幕常亮而发送亮屏指令的正常行为。
 
如需退出屏幕常亮，有以下方式：
 

- 方式一：在无线连接面板中单击停止屏幕常亮。

- 方式二：断开设备连接。

 
退出后，DevEco Studio将停止发送亮屏指令，设备可正常进入休眠。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/Ek2M6746QIOCN26Hsrx1dA/zh-cn_image_0000002792001202.png)
 

- 通过hdc连接，关于hdc工具的使用指导请参考[hdc](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc)。
```bash
hdc tconn 设备IP地址:端口号
```
 

 



- 在界面上方选择模块后，单击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/sNR9vnbORMmMlECWxIPbQQ/zh-cn_image_0000002791841224.png)。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/3qemcXx1R0aKeHndIir8Vw/zh-cn_image_0000002820681159.png)
 



- DevEco Studio启动HAP的编译构建和安装。安装成功后，设备会自动运行安装的HarmonyOS应用/元服务。
