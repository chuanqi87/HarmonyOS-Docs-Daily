[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-multi-thread-check)

[]()[]()  
# 方舟运行时检测
 

[]()[]()
#### 方舟多线程检测

在JS运行时环境中，多线程的安全问题是一个重要的考虑因素。由于JavaScript主线程是单线程的，在主线程中创建的JS对象（尤其是DOM相关对象）只能在主线程上进行操作。如果违反了这一规则，就会导致多线程安全问题。针对该场景，DevEco Studio集成多线程检测能力，并通过FaultLog展示错误的堆栈详情及导致错误的代码行。关于多线程检测的原理请参考[原理介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-ark-runtime-detection#section18515155816101)。
 
开启多线程检测会有较大性能损耗，请开发者按需开启。
 
 
[]()[]()
#### [h2]开启方舟多线程检测

可通过以下方式开启方舟多线程检测。
 

- 方式一
点击Run > Edit Configurations > Diagnostics，勾选Multi Thread Check。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/VKV1KQPGRS684POsWLqOoA/zh-cn_image_0000002779567500.png)
 

 

- 方式二
通过命令行开启。
 
```bash
hdc shell aa start -a {abilityName} -b {bundleName} -R
```
 

 
 

- 方式三
通过调用[setMultithreadingDetectionEnabled接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-util#setmultithreadingdetectionenabled23)开启。
 

 
[]()[]()
#### [h2]使用方舟多线程检测


- 运行或调试当前应用。

- 当程序出现多线程安全问题时，会弹出Crash log信息，点击信息中的链接即可跳转至引起多线程安全问题的代码处。关于多线程安全问题的分析方法请参考[使用Node-API接口产生的异常日志/崩溃分析](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/use-napi-about-crash)。


如果是通过方式三调用setMultithreadingDetectionEnabled接口开启，发生多线程安全问题时，该接口支持应用崩溃和不崩溃两种场景。若设置为崩溃，则应用退出并生成cppcrash日志；若设置为不崩溃，应用不会退出，同时生成arktsenvsan日志，此时应用可通过[hiAppEvent订阅地址越界事件](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hiappevent-watcher-address-sanitizer-events-arkts)来感知多线程安全问题，并生成hilog日志。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/xBAL-TnWT4-iEVuP9XlBiA/zh-cn_image_0000002808767079.png)
 



 
 
[]()[]()
#### 方舟native模块加载异常信息增强

在进行ArkTS项目开发中可能存在需要加载native模块的场景，开启方舟native模块加载异常信息增强功能后，可以丰富ArkTS项目中因加载native模块导致的报错信息，以便更准确地进行native问题定位。
 
 
[]()[]()
#### [h2]开启方舟native模块加载异常信息增强

可以通过以下两种方式开启方舟native模块加载异常信息增强。
 

- 方式一
点击Run > Edit Configurations > Diagnostics，勾选Enhanced Error Info。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/TgRN3zoXSNeSCLtmd4Z79Q/zh-cn_image_0000002808887161.png)
 

 

- 方式二
通过命令行开启。
 
```bash
hdc shell aa start {abilityName} {bundleName} -E
```
 

 
 
[]()[]()
#### [h2]使用方舟native模块加载异常信息增强


- 运行或调试当前应用。

- 当程序出现因native模块加载导致的报错信息时，会显示更详细准确的错误信息。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/vT_vLWBFSweatXrzjr7mrQ/zh-cn_image_0000002779407524.png)
