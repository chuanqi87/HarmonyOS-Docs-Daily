[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-tsan)

[]()[]()  
# 使用TSan检测线程错误
 

TSan（ThreadSanitizer）是一个检测数据竞争的工具。它包含一个编译器插桩模块和一个运行时库。TSan开启后，会使性能降低5到15倍，同时使内存占用率提高5到10倍。关于TSan的检测原理请参考[TSan](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-tsan-detection)。
 
[]()[]()
#### 约束与限制


- ASan、TSan、UBSan、HWASan不能同时开启，四个只能开启其中一个。

- TSan开启后会申请大量虚拟内存，其他申请大虚拟内存的功能（如gpu图形渲染）可能会受影响。

 
 
[]()[]()
#### 开启TSan

可通过以下两种方式开启TSan。
 
 
[]()[]()
#### [h2]方式一


- 点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/rEkqiA_xSM2IP4zBYDmsAg/zh-cn_image_0000002810327186.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/C8Ru0l0hTHOtyaiHn2FF0Q/zh-cn_image_0000002810327184.png)按钮打开配置界面。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/SmIK_beiQ169Mmuhtl18qQ/zh-cn_image_0000002810167210.png)
 

- 在配置界面点击故障分析，勾选数据竞争检测。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/SjRWokBOQliBl4Ij7lKDvQ/zh-cn_image_0000002838367113.png)
 

- 如果有引用本地library，需在library模块的build-profile.json5文件中，配置arguments字段值为“-DOHOS_ENABLE_TSAN=ON”，表示以TSan模式编译so文件。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/oVoSesxER1Cv7CswE4E99Q/zh-cn_image_0000002838447133.png)
 

 
 
[]()[]()
#### [h2]方式二


- 修改工程目录下AppScope/app.json5，添加TSan配置开关。
```screen
 "tsanEnabled": true
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/HCGjtak3RbaMPMq9eErg_g/zh-cn_image_0000002810327182.png)
 

- 设置模块级构建TSan插桩。
在需要开启TSan的模块中，通过添加构建参数开启TSan检测插桩，在对应模块的模块级build-profile.json5中添加命令参数：
 
```screen
"arguments": "-DOHOS_ENABLE_TSAN=ON"
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/p0hV3IuORtGj1UHXJ8Rr0g/zh-cn_image_0000002838447131.png)
 

 
 
[]()[]()
#### 使用TSan


- 运行或调试当前应用。

- 当程序出现线程错误时，弹出TSan log信息，点击信息中的链接即可跳转至引起线程错误的代码处。日志中的异常检测类型请参考[TSan异常检测类型](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-tsan-detection#tsan异常检测类型)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/rWDEpNoQRxGpJArnIoud_w/zh-cn_image_0000002810167192.png)
