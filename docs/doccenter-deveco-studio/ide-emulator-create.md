[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-create)

[]()[]()  
# 创建模拟器
 

有网络环境可参考以下步骤创建模拟器，如果是无网络环境，请查看[离线部署模拟器](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-no-network)。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/XdgzPu4oSRW5MqWKk7DMvA/note_3.0-zh-cn.png) 

在macOS中，您可能在活动监视器中发现模拟器进程占用的内存超过设置的内存。实际上，活动监视器中的Memory并不代表模拟器进程实际使用的物理内存，更多详情请参考[本地模拟器启动与运行问题排查常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/app-running-faq-0003)。
 

 
[]()[]()
#### 使用预置的模拟器

从DevEco Studio 6.1.0 Beta2版本开始，如果本地没有模拟器，DevEco Studio会预置模拟器，开发者无需创建即可快速使用。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/zWadVUhRSzajlCsSAromEQ/note_3.0-zh-cn.png) 

该功能仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。
 

 

- 选择预置模拟器：在设备选择框中，选择预置的模拟器。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/Y0sTfQZ3TQe1hlgd8S9yOw/zh-cn_image_0000002821822081.png)
 

- 下载镜像：首次使用时需要下载模拟器镜像，可通过以下任一方式完成。

- 方式一：点击运行按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/x3GpTSUwQ8SWxxl2hSNbBQ/zh-cn_image_0000002792862202.png)，根据界面提示下载镜像。

- 方式二：点击菜单栏Tools > Device Manager >![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/Y7W0LxUZR2GB0o5IXhu2kg/zh-cn_image_0000002821742089.png)下载镜像。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/3NTUEj7ATA-sRQt8PvOJ1A/zh-cn_image_0000002821742125.png)
 

 

- 运行使用：镜像下载完成后，点击运行按钮，即可一键完成启动模拟器、编译构建、推包运行操作。

 
 
[]()[]()
#### 创建新的模拟器

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/UcxtAC0pSneY4v1SgY6paA/note_3.0-zh-cn.png) 

创建模拟器时，如果无法选择模拟器支持的设备类型，请排查当前电脑环境或华为账号是否在模拟器支持的国家/地区内，或DevEco Studio是否升级到对应版本，模拟器支持的国家/地区、设备类型的起始版本号请参考[设备支持类型](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-devicetype)。
 

 

- 点击菜单栏的Tools > Device Manager，点击右下角的Edit设置模拟器实例的存储路径Local Emulator Location，Mac默认存储在~/.Huawei/Emulator/deployed下，Windows默认存储在C:\Users\xxx\AppData\Local\Huawei\Emulator\deployed下。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/JHBfSGVRSIe6UNJkY-bjOg/zh-cn_image_0000002792862124.png)
 



- 在Local Emulator页签中，单击右下角的New Emulator按钮，创建一个模拟器。


在模拟器配置界面，可以选择一个默认的设备模板，首次使用时需点击设备右侧的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/jPPdnOVkRNmivT5MKLzHTw/zh-cn_image_0000002821742061.png)下载模拟器镜像，您也可以在该界面更新或删除不同设备的模拟器镜像。
 
单击Edit可以设置镜像文件的存储路径。macOS默认存储在~/Library/Huawei/Sdk下，Windows默认存储在C:\Users\xxx\AppData\Local\Huawei\Sdk下。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/zZauF6RoSJCzLgLoMX8Bcg/note_3.0-zh-cn.png) 

如果配置界面显示异常，例如设备列表为空等，可先关闭DevEco Studio，并进入~/Library/Huawei（Windows路径为C:\Users\xxx\AppData\Local\Huawei）目录，删除DevEcoStudiox.x文件夹（如DevEcoStudio6.0，具体文件夹名称和安装的DevEco Studio版本相关）以清理缓存。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/kkLUxkZlQPKqpXubIwAkZA/zh-cn_image_0000002793022168.png)
 

 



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
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/9vcqsaLyTjOYrt-R9lFfYg/zh-cn_image_0000002821742101.png)
 

 

 



- 启动模拟器，有两种方式。



- 从DevEco Studio 6.1.0 Beta2版本开始，创建后的模拟器会展示在设备列表中（最多10个），选择模拟器后，点击运行按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/a1qH1dDCTayGko-3xF24bA/zh-cn_image_0000002792862214.png)，即可一键完成启动模拟器、编译构建、推包运行操作。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/UDCBkAiKRYGghaWi4Lqf1A/zh-cn_image_0000002821822069.png)
 

- 在设备管理器页面，单击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/7ca4nfZMQRi4ftt5a33qdQ/zh-cn_image_0000002792862092.png)启动模拟器。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/XpWaf6C6T6G_vbwviDAKcw/zh-cn_image_0000002793022156.png)
 

 

 



- 单击DevEco Studio的Run > Run '模块名称'或![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/Hdcz2fK-TmWS1gT3ot61Lw/zh-cn_image_0000002821742015.png)。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/JbJi1BtTT22XggZ_p-ahjQ/zh-cn_image_0000002793022096.png)
 



- DevEco Studio会启动应用/元服务的编译构建与推包，完成后应用/元服务即可运行在模拟器上。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/HGyVqqc9R92AtWNq3L1uPg/zh-cn_image_0000002793022060.png)
