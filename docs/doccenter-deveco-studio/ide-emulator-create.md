[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-create)

[]()[]()  
# 创建模拟器
 

有网络环境可参考以下步骤创建模拟器，如果是无网络环境，请查看[离线部署模拟器](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-no-network)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/3w0m2HaVQc-gme9Vl-BXZw/note_3.0-zh-cn.png) 

在macOS中，您可能在活动监视器中发现模拟器进程占用的内存超过设置的内存。实际上，活动监视器中的Memory并不代表模拟器进程实际使用的物理内存，更多详情请参考[本地模拟器启动与运行问题排查常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/app-running-faq-0003)。
 

 
[]()[]()
#### 使用预置的模拟器

从DevEco Studio 6.1.0 Beta2版本开始，如果本地没有模拟器，DevEco Studio会预置模拟器，开发者无需创建即可快速使用。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/BQHZm-2tQ2eBEHe-wWLTmQ/note_3.0-zh-cn.png) 

该功能仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。
 

 

- 选择预置模拟器：在设备选择框中，选择预置的模拟器。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/PvQc8RP_T0uS0b5ImMB0oA/zh-cn_image_0000002808884763.png)
 

- 下载镜像：首次使用时需要下载模拟器镜像，可通过以下任一方式完成。

- 方式一：点击运行按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/2iw27SnISfyy4xklD1aqaQ/zh-cn_image_0000002808884769.png)，根据界面提示下载镜像。

- 方式二：点击菜单栏Tools > Device Manager >![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/3kaBZbM-Sh6VPl9QgQdJ4Q/zh-cn_image_0000002779565100.png)下载镜像。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/1HcfrmGGQtiMW2I44wwEvQ/zh-cn_image_0000002808764691.png)
 

 

- 运行使用：镜像下载完成后，点击运行按钮，即可一键完成启动模拟器、编译构建、推包运行操作。

 
 
[]()[]()
#### 创建新的模拟器

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/19DsIh-jRBaQhCLxSDRXoA/note_3.0-zh-cn.png) 

创建模拟器时，如果无法选择模拟器支持的设备类型，请排查当前电脑环境或华为账号是否在模拟器支持的国家/地区内，或DevEco Studio是否升级到对应版本，模拟器支持的国家/地区、设备类型的起始版本号请参考[设备支持类型](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-devicetype)。
 

 

- 点击菜单栏的Tools > Device Manager，点击右下角的Edit设置模拟器实例的存储路径Local Emulator Location，Mac默认存储在~/.Huawei/Emulator/deployed下，Windows默认存储在C:\Users\xxx\AppData\Local\Huawei\Emulator\deployed下。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/wU1vlDJ0RbqvuZw-XFfO6w/zh-cn_image_0000002779565106.png)
 



- 在Local Emulator页签中，单击右下角的New Emulator按钮，创建一个模拟器。


在模拟器配置界面，可以选择一个默认的设备模板，首次使用时需点击设备右侧的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/Z7rO6Ls-S5S5MNYKq0Qp6w/zh-cn_image_0000002779405106.png)下载模拟器镜像，您也可以在该界面更新或删除不同设备的模拟器镜像。
 
单击Edit可以设置镜像文件的存储路径。macOS默认存储在~/Library/Huawei/Sdk下，Windows默认存储在C:\Users\xxx\AppData\Local\Huawei\Sdk下。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/hhDfU-73R--IGt78zd-avQ/note_3.0-zh-cn.png) 

如果配置界面显示异常，例如设备列表为空等，可先关闭DevEco Studio，并进入~/Library/Huawei（Windows路径为C:\Users\xxx\AppData\Local\Huawei）目录，删除DevEcoStudiox.x文件夹（如DevEcoStudio6.0，具体文件夹名称和安装的DevEco Studio版本相关）以清理缓存。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/6i-d5AsWRqew5mfT3yK2OQ/zh-cn_image_0000002808764687.png)
 

 



- 单击Next，设置设备相关的参数。



- Name：设置模拟器的名称。

- Screen Profile：从DevEco Studio 6.0.0 Beta1版本开始，部分设备支持选择预置的机型配置或自定义屏幕配置，具体支持的设备请参考[自定义屏幕配置](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-customize-screen-configuration)。可点击下拉框选择预置的机型配置，也可点击Customize自定义配置，在自定义配置的情况下可以对屏幕尺寸、分辨率和DPI进行修改，取值范围参考界面提示。
如果是Car设备，还支持新增或删除屏幕，关于多屏能力的介绍请参考[Car设备多屏能力](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-more-features#section5710121118389)。
 

- Screen size：屏幕的对角线长度，单位为inch。

- Resolution：分辨率，包括宽度和高度，单位为px。

- DPI：像素密度，DPI 越高，UI组件占用的像素点越多，从而提供更精细的显示效果。

 

- Boot options：模拟器启动方式。从DevEco Studio 6.1.0 Beta1版本开始支持。

- Cold boot：冷启动，以开机启动的方式重新启动。

- Quick boot：热启动，启动时加载上次关闭时保存的快照，启动后会恢复至上次关闭时的状态。

 

- Memory：设置模拟器的内存。

- Storage：设置模拟器的存储空间。

 
确认所有参数后，点击Finish创建模拟器。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/o3EJWUPqQkywmEQWXwu2qQ/zh-cn_image_0000002808884767.png)
 

 

 



- 启动模拟器，有两种方式。



- 从DevEco Studio 6.1.0 Beta2版本开始，创建后的模拟器会展示在设备列表中（最多10个），选择模拟器后，点击运行按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/C_acrD9dSdmvKQlflvanVw/zh-cn_image_0000002808764695.png)，即可一键完成启动模拟器、编译构建、推包运行操作。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/twSVCi3lTAe3KFgaolsuag/zh-cn_image_0000002779405118.png)
 

- 在设备管理器页面，单击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/ZUIJ-jCPSLmqNQZGwPyeQQ/zh-cn_image_0000002808884743.png)启动模拟器。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/s6aVwdrxTgSYKfBD2U8Ojg/zh-cn_image_0000002779565104.png)
 

 

 



- 单击DevEco Studio的Run > Run '模块名称'或![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/UGb-1zxdTTSChnDQLsN9tw/zh-cn_image_0000002779405110.png)。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/vmlDcjhwRKiaT_Avz7bUJw/zh-cn_image_0000002779565114.png)
 



- DevEco Studio会启动应用/元服务的编译构建与推包，完成后应用/元服务即可运行在模拟器上。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/3p2hBJhSSNmaIHa2_V6O1A/zh-cn_image_0000002808884749.png)
