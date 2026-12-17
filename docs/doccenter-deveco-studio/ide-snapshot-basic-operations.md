[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-snapshot-basic-operations)

[]()[]()  
# Snapshot模板基本操作
 

[]()[]()
#### 功能介绍

针对方舟虚拟机，DevEco Profiler提供了内存快照分析能力，结合Memory实时占用情况，分析不同时刻的方舟虚拟机内存对象占用情况及差异。
 
Snapshot模板支持的泳道包括：Memory、ArkTS Snapshot。本文介绍ArkTS Snapshot泳道，Memory泳道的详细信息请参考[Allocation分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-allocations-memory#li6600547121414)。
 
 
[]()[]()
#### 约束与限制

由于隐私安全政策，已上架应用市场的应用不支持使用Snapshot分析模板。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/lAwgGNuIQfm89RPoO0F80w/note_3.0-zh-cn.png) 

任务分析前，需创建Snapshot分析任务并录制相关数据，操作方法可参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/deep-recording)，或在[会话区](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-session)选择Open File，导入历史数据。
 

 
 
[]()[]()
#### 查看快照详情


- 单击ArkTS Snapshot泳道的options下拉列表，可以设置是否需要抓取基础类型number的数据。默认不抓取。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/X9r4gi_ISwWgbvlEwkZ9ew/zh-cn_image_0000002821743657.png)
 



- 开始录制后观察Memory泳道的内存使用情况，在需要定位的时刻单击任务左上角的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/Dw4GOmX8TISLCH6Mu3Zykg/zh-cn_image_0000002793023716.png)启动一次快照，一次快照完成后会在ArkTS Snapshot泳道出现紫色区块。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/r0_fgmwMSo-cI3QdP5NGVw/zh-cn_image_0000002792863754.png)
 
点选ArkTS Snapshot泳道的紫色区块，Statistics区域显示当前快照的详细信息：
 

- Constructor：构造器。

- Count：该对象的数量。

- Distance：从GC Root到这个对象的距离。

- Shallow Size：该对象的实际大小。

- []()[]()Retained Size：当前对象释放时，总共可以释放的内存大小。

- Native Size：该对象所引用的Native内存大小。

- Retained Native Size：当前对象释放时，总共可以释放的Native内存大小。

- 带![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/2r7-REa0QLSYaWwJapn6uA/zh-cn_image_0000002792863728.png)标识的对象，表示其为全局对象，可以通过全局window对象直接访问。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/CyuTtvMbRvGZnlYKAUMbSg/note_3.0-zh-cn.png) 


- 在任务录制过程中，单击分析窗口左上角的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/f8Tt-8ILSbi7eylxg9cK7g/zh-cn_image_0000002792863712.png)可启动内存回收机制。

- 当方舟虚拟机的调优对象的某个程序/进程占用的部分内存空间在后续操作中不再被该对象访问时，内存回收机制会自动将这部分空间归还给系统，降低程序错误概率，减少不必要的内存损耗。

 

 



 
 
[]()[]()
#### 比较快照差异

在ArkTS Snapshot泳道的Comparison区域，点击任一快照作为base，在CompareTo下拉框选择的快照作为Target，即可得到两次快照信息的比较结果。比较内容包括新增数、删除数、个数增量、分配大小、释放大小、大小增量等等。通过不断对比，可快速分析和定位内存问题的具体位置。
 

 
从26.0.1版本开始，Comparison区域中Size Delta(Allocate/Free)列名称变更为Shallow Size Delta(Allocate/Free)，以及新增Retained Size Delta(Allocate/Free)列，用于分析持有内存的大小增量。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/u2QPcbXfSJ-BJarjJUsABA/zh-cn_image_0000002821823643.png)
 
 
[]()[]()
#### 应用对象名称解析

方舟系统目前有方舟应用对象、系统内部框架对象、其他JS对象三类对象，从DevEco Studio 6.0.0 Beta1版本开始， ArkTS Snapshot泳道支持对应用对象类的名称进行解析，帮助开发者快速定位问题所在的源码位置，从而提升问题定位效率。
 

- 系统内部框架对象：用于描述HarmonyOS操作系统底层框架的核心对象，提供基础系统能力。为方便开发者查看，当前在Statistics中此类对象均归类到（framework）构造器节点下。此类对象均以_GLOBAL开头。

- 方舟应用对象：用于表示HarmonyOS应用中的具体组件、模块或资源。方舟应用对象需按照以下格式命名展示：
```screen
com.example.app/MainModule@1.0.0/src/main/ets/MainPage.ets#MainPage(line: 10)[MainModule] //格式为BundleName/SelfModule@Version/FilePath/File#Class(line: xx)[RefModule]
```
 

- 其他JS对象：用于描述方舟运行时中与JavaScript引擎相关的对象，提供JS语言层面的基础能力。例如：JSArray、JSSharedObject等。

 
在 Snapshot分析模板中，支持在Attributes页签点击方舟应用对象名称查看当前所选方舟应用对象的解析结果，便于确认问题出现的位置。各参数含义如下：
 

- Module：模块信息。

- Class：属性名称。

- Path：编译后的源码路径。支持通过点击属性名称旁边的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/7ueyt5jdRvGrIcMFHAHAPg/zh-cn_image_0000002792863710.png)图标直接跳转至工程中的代码位置，方便开发者快速调试。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/53pUTqPLTkOPVyCzha_wLg/zh-cn_image_0000002792863746.png)
 
若应用编译模式是release，且启用了源码混淆，方舟应用对象将展示混淆后的数据。支持在Attributes页签查看当前所选应用对象的源码信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/7H6EFyt8QKGH8A4khKggGA/zh-cn_image_0000002821823645.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/uVHxFXatRTKqx0RRzyY55A/note_3.0-zh-cn.png) 


- 确保工程代码路径与解析信息匹配，否则跳转可能失败。

- 系统内部框架对象（framework）仅提供基本信息，不支持跳转。

- 对象名称后的line=0时表示无效行号，不支持跳转。

 

 
 
[]()[]()
#### 查看节点属性和引用链

在ArkTS Snapshot泳道的Statistics区域和Comparison区域中，展开所有实例对象节点，可看到fields和references，分别表示该实例对象的属性和该实例对象的引用链信息，或者点击实例对象，在右侧More区域中查找Fields和References。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/E3uuue0HRhuZWHpadKebyQ/zh-cn_image_0000002821743617.png)
 
 
[]()[]()
#### 节点跳转

在ArkTS Snapshot泳道的Comparison区域中，查看内存对象、对象属性及其引用链时，若要查看某一对象的详细信息，可以单击该对象所在行行尾的跳转图标跳转至该对象所在的Statistics区域并定位至该对象所在的位置，以查看该对象的详细信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/Q4xX6mX0R1K-2HRqmiqLNA/zh-cn_image_0000002792863744.png)
 
 
[]()[]()
#### 历史节点前进和后退

当在ArkTS Snapshot泳道的Comparison和Statistics之间进行节点跳转后，单击详情区域左下角的左右箭头可以前进或者后退至下一个或上一个历史节点，以便快速在多个历史节点之间跳转查看。当箭头为激活状态时，表示前进/后退功能可用，当箭头为灰色状态时则代表无法使用该功能。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/iaTpJiJOQKKTSQtkk1ZaXQ/zh-cn_image_0000002793023680.png)
 
 
[]()[]()
#### 获取节点支配树

从26.0.0版本开始，ArkTS Snapshot泳道支持一键获取节点支配树，系统会以GC Roots为根节点构建内存对象的支配树。选中一个实例结点后，在右侧Dominator Paths页签查看支配树。
 
在支配树结构中，若到达目标对象的任何路径都必须经过某节点，则该节点即为其支配者。通过展示从GC Roots到目标实例在支配树上的支配链，系统能够剥离错综复杂的冗余与交叉引用，直接定位到内存泄漏的支配者。断开路径上的支配者即可释放关联内存，从而更精准、高效地解决内存泄漏问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/E2LSV5_zRQGa-4fjIx7fdg/zh-cn_image_0000002793023672.png)
 
 
[]()[]()
#### 引用链向最小引用距离展开

ArkTS Snapshot泳道支持一键向引用链最小的引用距离方向展开。系统会计算从GC Roots垃圾收集器根到选定实例对象的最短路径（最短路径是指Distance逐渐-1的路径，最终抵达Distance = 1的节点），通过最短路径，能够清晰地看到该对象的句柄被哪些对象持有，快速定位问题产生的根源。
 
 
[]()[]()
#### [h2]DevEco Studio 6.1.0 Beta2及以上版本

选择一个实例节点，系统会计算从GC Roots到选定对象的最短路径，并在右侧Shortest Paths页签展示。
 
从26.0.0版本开始，点击Shortest Paths页签左侧的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/RL6Mx4HvTZ29uZQvXdg1Ng/zh-cn_image_0000002793023694.png)按钮，可将页签中的数据导出到本地进行保存。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/I3edN6DeRbWEXqh4-ZZfoA/zh-cn_image_0000002792863732.png)
 

 
从26.0.0版本开始，若应用编译模式为release，且启用了源码混淆，Constructor将展示混淆后的源码路径。若调试应用工程存在对应的nameCache文件，点击Show SourceClassName按钮，即可显示混淆前的源码路径，否则需要导入调试应用对应的nameCache文件后再点击按钮。
 
此外，若调试应用工程存在对应的SourceMap文件，点击源码路径旁边的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/Y5CgCtf_QAa_TLaz26jZuw/zh-cn_image_0000002793023700.png)图标，可直接跳转至工程中的代码位置，方便开发者快速调试，否则需要导入调试应用对应的SourceMap文件后再点击按钮跳转到源码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/zr_25YSmRRqgQtrylrWNfw/zh-cn_image_0000002821743625.png)
 
 
[]()[]()
#### [h2]DevEco Studio 6.1.0 Beta2以下版本

选择一个实例节点，底部搜索栏的Path to GC Root按钮呈可点击状态。点击该按钮选择搜索模式并确认，系统会计算从GC Roots到选定对象的最短路径，并在右侧Shortest Paths页签展示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/leIDz1rtQaeT9275ZoVoog/zh-cn_image_0000002821743659.png)
 
目前支持单根路径搜索、指定数量的根路径搜索和展示所有根路径三种搜索模式，默认为单根搜索。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/EwrXzfPhT--tbHyukNU4Ug/zh-cn_image_0000002821823631.png)
 
设置完搜索模式后点击OK，右侧more区域会自动跳转至Shortest Paths页面展示搜索结果。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/pz66iZR9TEmd5LQ0wplcyw/zh-cn_image_0000002793023708.png)
 
 
[]()[]()
#### 合并展示最小引用距离

 
从DevEco Studio 6.1.1 Beta1版本开始，在ArkTS Snapshot泳道的Statistics区域中，选中一个构造器或实例结点，点击底部搜索栏的References按钮并确认，在右侧Merged Incoming References页签可查看该节点构造器下的所有实例到GC Roots的最短路径。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/PQffo6QeREmtUTcXM3trBg/zh-cn_image_0000002792863748.png)
 

 
从26.0.1版本开始，在ArkTS Snapshot泳道的Statistics区域中，选择一个构造器或者按住鼠标左键拖选（或使用快捷键Ctrl+Click，macOS中为Command+Click）多个构造器后，点击底部搜索栏的References按钮并确认，在右侧Merged Shortest Paths页签可查看构造器下的所有实例到GC Roots的最短路径，或者切换方向查看GC Roots到构造器下所有实例的最短路径。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/luX62QjETBmsrZGwt-E3RQ/zh-cn_image_0000002821743631.png)
 
[]()[]()
#### 聚类展示构造器或对象

 
[]()[]()
#### [h2]26.0.1及以上版本

ArkTS Snapshot泳道的Statistics区域和Comparison区域支持的聚类规则、构造器或对象如下。
 
当前支持的构造器类型包括：所有构造器节点（GlobalEnv、GlobalObject、HiddenClass(NonMovable)、SourceTextModule、Promise、PromiseRecord、PromiseCapability、(handle)除外）。其中，(handle)中的LocalHandleRoot、GlobalHandleRoot对象支持聚类展示。
 
当前支持的聚类规则包括：Merge Shortest Paths、Merge Same Property、Merge Same Property and Shortest Paths、Merge Same Name、Merge Native List、Merge Same Name and Native List。
 

- Merge Shortest Paths：最短引用链聚类。以对象到GC Roots的最短引用链进行聚类展示，用"->"拼接。

- Merge Same Property：属性聚类。

- JSArray：以“属性名”进行聚类展示，用","拼接。

- Proxy：以属性“target”的值进行聚类展示，用","拼接。

- PromiseReaction：以属性“handler”的值进行聚类展示，用","拼接。

- 其他支持该聚类规则的构造器：以“属性名 :: 属性值”进行聚类展示，用","拼接。

 

- Merge Same Property and Shortest Paths：属性+最短引用链聚类。属性聚类后与最短引用链聚类后，用"|"拼接。

- Merge Same Name：名称聚类。

- LocalHandleRoot、GlobalHandleRoot：该节点下fields的显示规则为"序号 :: 属性名称"，将fieIds下相同名称的属性进行聚类展示。

- 其他支持该聚类规则的构造器：将相同名称的实例进行聚类展示。

 

- Merge Native List：原生列表聚类。将右侧Native List区域的实例对象Native堆栈信息进行聚类展示。

- 若无Native List区域或Native List区域无数据，以“NoNativeCallTree”进行聚类展示。

- 若Native List区域均为系统代码，以“全部调用栈”进行聚类展示，用"->"拼接。

- 若Native List区域包含开发者自定义代码与系统代码，以“开发者自定义代码”进行聚类展示，用"->"拼接。

 

- Merge Same Name and Native List：名称+原生列表聚类。名称聚类后与原生列表聚类后用"|"拼接。

 
构造器或对象适用的聚类规则如下：
  


 | 
构造器或对象
   | 
支持的聚类规则
  
  
 | 
所有构造器节点
 
（GlobalEnv、GlobalObject、HiddenClass(NonMovable)、SourceTextModule、Promise、PromiseRecord、PromiseCapability、(handle)、(string)、(closure)、(framework)、(array)除外）
   | 
Merge Shortest Paths、Merge Same Property、Merge Same Property and Shortest Paths
  
 
 | 
(string)
   | 
Merge Shortest Paths
  
 
 | 
(closure)、(framework)、(array)
   | 
Merge Shortest Paths、Merge Same Property、Merge Same Property and Shortest Paths、Merge Same Name
  
 
 | 
LocalHandleRoot、GlobalHandleRoot
   | 
Merge Same Name、Merge Native List、Merge Same Name and Native List
  
  
 
 
对于不支持聚类的构造器节点，具体原因如下：
  


 | 
构造器节点
   | 
不支持聚类的原因
  
  
 | 
GlobalEnv、GlobalObject
   | 
虚拟机唯一对象，无需聚类。
  
 
 | 
HiddenClass(NonMovable)
   | 
虚拟机内部创建，与对象存放地址有关，开发者无需关注，无需聚类。
  
 
 | 
SourceTextModule
   | 
系统侧创建用于管理模块级对象的，每个SourceTextModule对应一个ts文件，已自动聚类。
  
 
 | 
Promise、PromiseRecord、PromiseCapability
   | 
异步任务创建时的内部使用对象，开发者无需关注，请参考PromiseReaction聚类结果。
  
 
 | 
(handle)
   | 
节点中的对象固定有四个，无需再做聚类。
  
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/878Oe5s-SHasYlUCtHo1dQ/note_3.0-zh-cn.png) 

对于LocalHandleRoot和GlobalHandleRoot对象，不同模板支持的聚类规则有所差异，具体为：
 

- [Allocation模板](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-allocations)支持Merge Same Name、Merge Native List、Merge Same Name and Native List三种聚类规则。

- Snapshot模板和[Commemory模板](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-commemory)仅支持Merge Same Name一种聚类规则。

 

 
在Statistics区域或Comparison区域选择构造器或对象后，底部搜索栏按钮呈可点击状态。点击该按钮并配置聚类规则，展开构造器时将按规则展示，以Statistics区域为例。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/dW7Bdf_qSpeXZ6NTdbkUlQ/note_3.0-zh-cn.png) 

Comparison区域进行聚类时，不单独区分New和Delete对象。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/pO17iOCZQqmoN2ySKkvl8g/zh-cn_image_0000002821743635.png)
 
选择不支持聚类的构造器节点时，鼠标放在底部按钮旁的问号图标上，会有提示词弹出，提示不支持聚类的原因。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/KV-7mvzkQ1iY1QSaK11X0w/zh-cn_image_0000002821743633.png)
 
 
[]()[]()
#### [h2]26.0.0版本

从26.0.0版本开始，ArkTS Snapshot泳道的Statistics区域支持按不同聚类规则展示构造器或对象。
 
当前支持的构造器类型包括：JSObject、JSSharedObject、JSArray、Proxy和 (string)，对象类型包括：LocalHandleRoot、GlobalHandleRoot。
 
当前支持的聚类规则包括：Merge Shortest Paths、Merge Same Property、Merge Same Property and Shortest Paths、ClassName、NativeList、Merge ClassName and NativeList。
 

- Merge Shortest Paths：最短引用链聚类。以对象到GC Roots的最短引用链进行聚类展示，用"->"拼接。

- Merge Same Property：属性聚类。

- JSObject、JSSharedObject：以“属性名 :: 属性值”进行聚类展示，用","拼接。

- JSArray：以“属性名”进行聚类展示，用","拼接。

- Proxy：以属性“target”的值进行聚类展示，用","拼接。

 

- Merge Same Property and Shortest Paths：属性+最短引用链聚类。属性聚类后与最短引用链聚类后，用"|"拼接。

- ClassName：类名聚类。将fieIds下相同的属性名进行聚类展示。

- NativeList：原生列表聚类。将右侧Native List区域的实例对象Native堆栈信息进行聚类展示。

- 若无Native List区域或Native List区域无数据，以“NoNativeCallTree”进行聚类展示。

- 若Native List区域均为系统代码，以“全部调用栈”进行聚类展示，用"->"拼接。

- 若Native List区域包含开发者自定义代码与系统代码，以“开发者自定义代码”进行聚类展示，用"->"拼接。

 

- Merge ClassName and NativeList：类名+原生列表聚类。类名聚类后与原生列表聚类后用"|"拼接。

 
构造器或对象适用的聚类规则如下：
  


 | 
构造器或对象
   | 
支持的聚类规则
  
  
 | 
JSObject
   | 
Merge Shortest Paths、Merge Same Property、Merge Same Property and Shortest Paths
  
 
 | 
JSSharedObject
   | 
Merge Shortest Paths、Merge Same Property、Merge Same Property and Shortest Paths
  
 
 | 
JSArray
   | 
Merge Shortest Paths、Merge Same Property、Merge Same Property and Shortest Paths
  
 
 | 
Proxy
   | 
Merge Shortest Paths、Merge Same Property、Merge Same Property and Shortest Paths
  
 
 | 
(string)
   | 
Merge Shortest Paths
  
 
 | 
LocalHandleRoot
   | 
ClassName、NativeList、Merge ClassName and NativeList
  
 
 | 
GlobalHandleRoot
   | 
ClassName、NativeList、Merge ClassName and NativeList
  
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/rWEWjCd3RsuvN40240dPmw/note_3.0-zh-cn.png) 

对于LocalHandleRoot和GlobalHandleRoot对象，不同模板支持的聚类规则有所差异，具体为：
 

- [Allocation模板](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-allocations)支持ClassName、NativeList、Merge ClassName and NativeList三种聚类规则。

- Snapshot模板和[Commemory模板](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-commemory)仅支持ClassName一种聚类规则。

 

 
选择构造器或对象后，底部搜索栏按钮呈可点击状态。点击该按钮并配置聚类规则，展开构造器时将按规则展示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/3mfX02cUSbu0yGdEklNT0w/zh-cn_image_0000002793023710.png)
 
 
[]()[]()
#### 引用链可视化

从DevEco Studio 6.0.0 Beta1版本开始，ArkTS Snapshot泳道支持将所有引用链以图表形式展示。系统会计算该节点周边的引用节点，并以关系图的形式清晰展示该对象的引用关系，便于定位问题产生的根源。
 
选择一个实例结点或reference引用关系节点后，底部搜索栏的Visualization按钮呈可点击状态。点击该按钮，配置搜索模式后，系统会计算该节点周边的引用节点，并跳转到Graph页签进行展示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/DcRmbx1QS8ePmfwEAGG0xw/zh-cn_image_0000002821823661.png)
 
目前支持最多展示30个周边节点，默认展示20个。当前支持以下两种优先级的引用链展开方式：
 

- Retained Size：按照Retained Size从大到小展示周边节点。

- Distance：按照Distance从小到大展示周边节点。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/DGqm-PLURp6ljGRz6bfVHw/zh-cn_image_0000002821743637.png)
 
设置完搜索模式后点击OK，底部页签会自动跳转至Graph页面展示搜索结果，红色标示的是中心节点，线段展示连接的两个节点之间的引用关系。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/Mv1876c1STyh9ma9ySbIoA/zh-cn_image_0000002793023712.png)
 
支持选中节点，右侧的More区域将展示该节点的详细信息，包括Fields、References、Dominator Paths和Shortest Paths页签。当鼠标悬浮在图形上的节点或线段时，悬浮框将展示对应的详细信息。图形区域支持拖动查看，使用Ctrl+鼠标滚轮可对图形进行缩放。
 
当在节点点击右键，展示的菜单列表包括以下选项：
 

- Show More References：展示当前节点更多的引用链。配置搜索模式后，重新生成以该节点为中心的引用链图形。

- Show Path to GC Root：展示当前节点到GC Root的路径。选择搜索模式后，重新生成以该节点为中心到GC Root的引用链图形。

- Redraw with this node：以该节点为中心重绘。

- Reveal in Statistics：在Statistics页面中显示该节点。

- Clear Diagram：清空当前图表中的所有内容。且清空底部栏的激活状态。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/F0WKWBqTQ4uHfzDyeHqAHw/zh-cn_image_0000002793023696.png)
 
点击Show More References、Show Path to GC Root和Redraw with this node选项后，单击详情区域左下角的左右箭头，可以前进或者后退至下一个或上一个历史图形，以便在多个（最多三个）可视化图形之间跳转查看。当箭头为激活状态时，表示可用，当箭头为灰色状态时则代表无法使用该功能。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/0wrHB-eDSteNfmnHino6VQ/zh-cn_image_0000002821743643.png)
 
 
[]()[]()
#### 搜索内存对象

 
ArkTS Snapshot泳道的Statistics区域和Comparison区域支持按对象名称搜索内存对象，在底部搜索框中输入对象名称即可进行模糊查询。
 
从26.0.0版本开始，Statistics区域底部搜索框支持通过对象id精确定位目标对象，格式为：@id。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/kvcI1SXRRhCzHsmpF_ybiQ/zh-cn_image_0000002821823637.png)
 
[]()[]()
#### 离线导入内存快照文件

26.0.0及以上版本，支持单独导入一个或多个.rawheap文件，同时工具会自动导入匹配的.jsleaklist文件，若匹配的.jsleaklist文件不存在，则导入失败；支持导入一个或多个.jsleaklist文件后，工具自动导入匹配的.rawheap文件；也支持先导入一个或多个.heapsnapshot或.rawheap文件，再手动导入匹配的.jsleaklist文件。
 
26.0.0以下版本，支持先导入一个或多个.heapsnapshot或.rawheap文件，再手动导入匹配的.jsleaklist文件。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/yHcRx6neSBG6EHEe6XNgPA/note_3.0-zh-cn.png) 


- 导入文件时，选择的 .rawheap 文件与匹配的 .jsleaklist 文件需位于同一文件夹下。

- 单个.heapsnapshot和.rawheap文件大小不超过1.5G，单个.jsleaklist文件大小不超过30M。

- 批量导入的文件数量不超过10个。

- 支持同时导入.rawheap和.jsleaklist文件。

- [JSLeakWatcher](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-js-leak-watcher)生成的文件中，.rawheap文件和.jsleaklist文件的文件名相同，则认为是匹配的。.jsleaklist文件与.heapsnapshot文件通过文件中的hash值匹配。

 

 

- 在DevEco Profiler主界面的Create Session区域中，单击Open File，导入.heapsnapshot、.rawheap或.jsleaklist文件。

- 离线导入文件成功后，在Leaks区域展示JSLeakWatcher监控采集到的内存泄漏对象。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/iICsBR_iS_atXVe7amZDGQ/zh-cn_image_0000002821823651.png)
 



 
 
[]()[]()
#### 解析内存对象

从DevEco Studio 6.1.0 Beta2开始，DevEco Profiler支持导入[代码混淆产物nameCache](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section19215122372720)文件和[ArkTS调试产物sourceMap](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section666114451518)文件，还原文件名称和文件路径。以nameCache文件为例。
 
文件导入前，Class为y10。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/xbosthxYQCuy5yMt6Nk_8w/zh-cn_image_0000002792863714.png)
 
点击工具栏![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/gqxQ0C8XQtqsYfUAVNCmOg/zh-cn_image_0000002792863734.png)按钮，导入nameCache文件，Class显示为文件名称TestLaunchPage。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/tJsFP7xaTa6Rjf0WmDQLQA/zh-cn_image_0000002821743629.png)
