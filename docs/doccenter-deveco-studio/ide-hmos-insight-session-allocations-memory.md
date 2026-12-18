[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-insight-session-allocations-memory)

[]()[]()  
# 内存分析介绍
 

在设备连接完成后，可按照如下方法查看内存分析结果：
 

- 构建应用前请参考模块级[build-profile.json5文件](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hvigor-build-profile)，增加strip字段并赋值为false（strip：是否移除当前模块.so文件中的符号表、调试信息，配置为false代表不移除）。采集函数栈解析符号需要附带符号表信息，无符号表信息可能采集不到函数名称，因此请录制模板前按照下图进行配置。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/vAvKGY-mSpKSnBL9UHUcWA/zh-cn_image_0000002810327100.png)
 

- 创建Allocation分析任务并录制相关数据，操作方法可参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-deep-recording)，或在[会话区](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-profiler-session)点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/RMtK_yF3TsO7nCQa7A3wlQ/zh-cn_image_0000002838447035.png)图标，导入历史数据。在录制前单击录制按钮旁![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/vsqoQfoJTlSD9iNP-zGnHw/zh-cn_image_0000002838447041.png)按钮，点击录制设置指定要录制的泳道。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/w-qMjbJMTn64sGX5LcVGgg/zh-cn_image_0000002838447045.png)
 


- Memory泳道：显示当前进程的物理内存使用情况，其度量方式包含：
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/hKnDNdC1Rdasm_bUbtjbfA/zh-cn_image_0000002810167098.png)PSS：进程独占内存和按比例分配共享库占用内存之和。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/ppvWwNUBTo66HXRGRg5CdQ/zh-cn_image_0000002838367017.png)RSS：进程独占内存和相关共享库占用内存之和。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/tu1KbT-URnyqJenQZf9n3g/zh-cn_image_0000002810167100.png)USS：进程独占内存。
 
默认只显示PSS的统计图，如需要查看USS或RSS，需要在Memory泳道的右上角点选相关数据类型。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/8gbEE9zHTiaAxcP6Lybo5A/zh-cn_image_0000002810327102.png)
 
展开Memory泳道，子泳道展示的是按照内存类型将进程PSS值拆分开的各个维度的内存信息，类型包含ArkTS Heap/Native Heap/GL/Graph/Guard/AnonPage Other/FilePage Other/Dev/Stack/.hap/.so/.ttf。默认展示其中的五个子泳道，如要显示其他子泳道，可以点击主泳道的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/OH-bxKJaRXOlnEpSXkEZdw/zh-cn_image_0000002810327092.png)图标并勾选其他泳道来查看。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/VgSHR1NnRm-VEg0lHukXdA/zh-cn_image_0000002810167116.png)
  


 | 
子泳道
   | 
说明
  
  
 | 
ArkTS Heap
   | 
ArkTS堆的内存占用。
  
 
 | 
Native Heap
   | 
Native层（主要是应用依赖的so库的C/C++代码）使用new/malloc分配的堆内存。
  
 
 | 
GL
   | 
包括应用和RS，应用为纹理内存，RS为纹理和图形渲染内存。
  
 
 | 
Graph
   | 
该进程按去重规则统计的dma内存占用，包括直接通过接口申请的dma buffer和通过allocator_host申请的dma buffer。
  
 
 | 
Guard
   | 
保护段所占内存。
  
 
 | 
AnonPage Other
   | 
其他所有匿名页所占内存（非heap、anon:native_heap、anon:ArkTS heap开头的匿名页）。
  
 
 | 
FilePage Other
   | 
其它映射到文件页但不能被归类到.so/.db/.ttf类型的内存占用。
  
 
 | 
Dev
   | 
进程加载的以/dev开头的文件所占内存。
  
 
 | 
Stack
   | 
栈内存。
  
 
 | 
.hap
   | 
进程加载的.hap文件所占内存。
  
 
 | 
.so
   | 
进程加载的.so动态库所占内存。
  
 
 | 
.ttf
   | 
进程加载的.ttf字体文件所占内存。
  
  
 
 

- Native Allocation泳道：显示具体的Native内存分配情况，包括静态统计数据、分配栈、每层函数栈消耗的Native内存等信息。由于隐私安全政策，已上架应用市场的应用不支持录制此泳道。
点击录制按钮旁![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/q4b6nlC2Q2iq4ZUdGlxjJA/zh-cn_image_0000002810327098.png)按钮，选择录制设置，可以设置是否为统计模式、统计间隔、最小跟踪内存、回栈深度、回栈模式。
 

 | 
设置项名称
   | 
说明
  
 
 | 
统计模式
   | 
该项配置代表是否开启统计模式采集数据，默认开启。开启后，数据会每隔Sampling Interval中设置的时间从设备端汇总并返回。当前版本尚不支持关闭。
  
 
 | 
采样间隔(秒)
   | 
统计时间间隔。 仅在统计模式下需要设置， 可设置范围为1s~3600s，默认为10s。
  
 
 | 
过滤大小(字节)
   | 
最小跟踪内存。 该参数表示最小抓取的内存大小。 可配置范围为0-65535Bytes, 默认为1024Bytes。
  
 
 | 
回栈深度
   | 
Native回栈深度。 可配置范围为5-100， 默认10层。
  
 
 | 
回栈模式
   | 
内存分配栈回栈模式。当前提供FP和DWARF两种回栈模式。FP回栈是通过帧指针（FP寄存器）链接栈帧，直接遍历调用链。DWARF回栈是基于编译器生成的DWARF调试信息进行栈回溯。默认FP回栈。
 
FP回栈性能更好，但在某些特定场景下（例如so的编译参数控制），FP回栈可能失效，此时可选择DWARF回栈尝试。
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/C5uPzz2yQ7y1aPpne-dU-w/note_3.0-zh-cn.png) 


- 设置的最小跟踪内存数值越小、回栈深度越大，对应用造成的影响就越大，可能会导致DevEco Profiler卡顿。请根据应用实际的调测情况进行合理设置。

- 统计模式用于不关注单次分配、关注应用较长时间的内存变化情况的场景，将指定的采样间隔内的数据做合并统计，以达到降低处理数据量，提高录制效率和时长的目的。设置的采样间隔为近似值，即尽可能地在接近这个时间内做统计汇总，存在一定的偏差，偏差不超过1s，这个偏差不会对内存分配的正确性产生影响。

- 使用统计模式时，录制的结束时间需要是采样间隔即采样周期的整数倍，例如当采样周期是10s时，停止录制时间建议在11s+/21s+，以此类推，留出余量给系统做数据处理与传输。

 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/hIFoAghBTiycekBUo5aMeQ/zh-cn_image_0000002810167108.png)
 

 
 

- 在目标泳道上长按鼠标左键并拖拽，框选要展示分析的时间段，Details区域中显示此时间段内指定类型的内存分析统计信息。

- Memory泳道：

- 主泳道的详情区域显示当前框选时间段内各采样点的应用内存PSS总和以及各种内存页面状态的内存占用总和。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/32V7Ckv-RGSkqWZ8d6slwQ/zh-cn_image_0000002810167112.png)
 

- 子泳道的详情区域显示该泳道所代表的内存类型的框选时间段内各采样点的PSS总和以及各种内存页面状态的实际占用情况。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/w8fT-F46Rt293BCTvxrbhw/notice_3.0-zh-cn.png) 

Graph字段统计方式为：计算/proc/process_dmabuf_info节点下该进程使用的内存大小。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/oRRTlkY_Qxu_bO4EEOABNA/zh-cn_image_0000002838367027.png)
 

 

- Native Allocation泳道：框选子泳道后显示具体的内存分配，包括静态统计数据、分配栈等。

- Statistics页签中显示该段时间内的静态分配情况，包括分配方式（Malloc或Mmap）、总分配内存大小、总分配次数、尚未释放的内存大小、尚未释放次数、已释放的内存大小、已释放次数。

- Call Trees页签显示线程的内存分配栈情况，包括函数地址或符号、分配大小、占比以及函数栈帧的类别等。单击任一行栈帧，More区域将显示经过该栈帧的分配内存最大的调用栈。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/wJEdu-0YRYayrgDew0DbXQ/zh-cn_image_0000002810167102.png)
