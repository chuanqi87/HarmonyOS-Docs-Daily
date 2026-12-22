[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-glossary)

[]()[]()  
# DevEco Profiler术语
 

[]()[]()
#### 异步栈缝合

在异步回栈时，可单击工具控制栏中的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/s_qlDoBmRyGKhS1UKMYaFg/zh-cn_image_0000002810431268.png)按钮，配置异步栈嵌套层数和异步回栈层数。
 
如下图中的start_malloc_xxx_work异步调用malloc_xxx_work，当开关未开启时，仅能回malloc_xxx_work栈帧；当开关开启后，支持回malloc_xxx_work栈帧和start_malloc_xxx_work栈帧。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/gtgvL-5jREOqOgQt2wtYlg/zh-cn_image_0000002838711193.png)
