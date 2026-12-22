[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-multi-thread-check)

[]()[]()  
# 方舟运行时检测
 

[]()[]()
#### 方舟多线程检测

在JS运行时环境中，多线程的安全问题是一个重要的考虑因素。由于JavaScript主线程是单线程的，在主线程中创建的JS对象（尤其是DOM相关对象）只能在主线程上进行操作。如果违反了这一规则，就会导致多线程安全问题。针对该场景，鸿蒙电脑DevEco Studio集成多线程检测能力，并通过FaultLog展示错误的堆栈详情及导致错误的代码行。关于多线程检测的原理请参考[原理介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-ark-runtime-detection#原理介绍)。
 
开启多线程检测会有较大性能损耗，请开发者按需开启。
 
 
[]()[]()
#### [h2]开启方舟多线程检测

可通过以下方式开启方舟多线程检测。
 

- 方式一

- 点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/RLjbD6chTL6w-n0NdOaD2Q/zh-cn_image_0000002810167262.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/Z6DbId_NTzWnqNgXKg2pGQ/zh-cn_image_0000002838367183.png)按钮打开配置界面。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/RxMBFWEfQv6tkRUf1H2AdA/zh-cn_image_0000002838367185.png)
 

- 在配置界面点击故障分析，勾选多线程检测。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/_Z0KbLD_SJePafNv2xlDiA/zh-cn_image_0000002810327246.png)
 

 

 

 

- 方式二
通过命令行开启。
 
```screen
hdc shell aa start -a {abilityName} -b {bundleName} -R
```
 

 
 
[]()[]()
#### [h2]使用方舟多线程检测


- 运行或调试当前应用。

- 当程序出现多线程安全问题时，会弹出Crash log信息，点击信息中的链接即可跳转至引起多线程安全问题的代码处。关于多线程安全问题的分析方法请参考[使用Node-API接口产生的异常日志/崩溃分析](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/use-napi-about-crash)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/cWwI9TKaSO2RHVdDT4dDhw/zh-cn_image_0000002838367181.png)
 

 
 
[]()[]()
#### 方舟native模块加载异常信息增强

在进行ArkTS项目开发中可能存在需要加载native模块的场景，开启方舟native模块加载异常信息增强功能后，可以丰富ArkTS项目中因加载native模块导致的报错信息，以便更准确地进行native问题定位。
 
 
[]()[]()
#### [h2]开启方舟native模块加载异常信息增强

可以通过以下两种方式开启方舟native模块加载异常信息增强。
 

- 方式一

- 点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/9gN9kyhVTH6qn_1zU0ujSg/zh-cn_image_0000002838447193.png)按钮，在菜单中点击Application并选择相应模块，点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/mRWcc_DPSl6O0UJ41Ajs2Q/zh-cn_image_0000002838447191.png)按钮打开配置界面。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/WdbYNgaCT0GMINeX4ooj0A/zh-cn_image_0000002810167266.png)
 

- 在配置界面点击故障分析，勾选增强错误信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/w0IBsBdOR9KIpWPErW9wRw/zh-cn_image_0000002810327250.png)
 

 

 

- 方式二
通过命令行开启。
 
```screen
hdc shell aa start {abilityName} {bundleName} -E
```
 

 
 
[]()[]()
#### [h2]使用方舟native模块加载异常信息增强


- 运行或调试当前应用。

- 当程序出现因native模块加载导致的报错信息时，会显示更详细准确的错误信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/3Hu_vP1dRduZ_Q8MxtDv3w/zh-cn_image_0000002810327248.png)
