[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hsp)

[]()[]()  
# 开发动态共享包
 

鸿蒙电脑DevEco Studio支持开发动态共享包[HSP（Harmony Shared Package）](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/in-app-hsp)。在应用/元服务开发过程中部分功能按需动态下载，或开发元服务场景时需要分包加载，可使用HSP实现相应功能。当有多个安装包需要资源共享时，也可利用HSP减少公共资源和代码重复打包。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/B-i57Rv2SHqKU4I68rtERw/note_3.0-zh-cn.png) 

HSP只支持在应用内共享，不支持跨应用共享。
 
HSP及其使用方都必须使用[模块化编译](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hvigor-esmodule-compile)模式。
 

 
[]()[]()
#### 创建HSP模块


- 点击菜单栏选择新建 > 模块，在工程中添加模块。

- 模板类型选择Shared Library。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/KjGypVv8ScqO4LuwSmXx7Q/zh-cn_image_0000002810326992.png)
 

- 在模块信息界面中，设置新添加的模块信息，设置完成后，单击确认完成创建。

- 模块名：新增模块的名称，如设置为sharedlibrary。

- 设备类型：支持的设备类型。

- Enable Native：是否创建一个用于调用C++代码的模块，勾选表示创建，未勾选表示不创建。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/LWurb8U8RiSeGNEuySVZtw/zh-cn_image_0000002838366923.png)
 
创建完成后，会在工程目录中生成库模块及相关文件。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/FC1DbIiATwKAsFX_e8kvfg/zh-cn_image_0000002838366925.png)
 

 
 
[]()[]()
#### 编译HSP模块

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/IqEBibsyST6iw4OCCI5USQ/note_3.0-zh-cn.png) 

如果HSP未开启[混淆](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-build-obfuscation)，则后续HSP被集成使用时，将不会再对HSP包进行混淆。
 

 
 
参考[应用内HSP开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/in-app-hsp)开发完库模块后，选中模块名，然后通过鼠标右键点击构建模块，进行编译构建，生成HSP。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/vgnB0uZ0QEmdV2rHtApHjA/zh-cn_image_0000002810167004.png)
 
打包HSP时，会同时默认打包出HAR，在模块下build目录下可以看到*.har和*.hsp。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/4e6KfI8iQmmVgOCwCC1JDQ/zh-cn_image_0000002838446935.png)
