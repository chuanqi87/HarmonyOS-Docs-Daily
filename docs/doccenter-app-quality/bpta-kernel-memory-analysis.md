[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-kernel-memory-analysis)

[]()[]()   
# 分析内核态内存
   
    
DevEco 工具堆内存抓栈功能说明
    
DevEco Studio Profiler插件Allocation模板可以帮助用户分析堆内存分配、释放的信息，memory mapping信息，调用栈信息。
    
     []()[]()     
#### 操作步骤
    
    
     
- 打开IDE后，选择Profiler。
     
- 点击Allocation选项。
     
- 点击Create Session创建录制会话。      
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/dkJ-ZNApQ76RGnVGyBAfZA/zh-cn_image_0000002370565340.png)

     
- 在筛选中勾选Memory。      
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/paAMiYRbQ7WTLqjuAAUvEA/zh-cn_image_0000002404125005.png)

     
- 点击按钮开始抓栈。      
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/5XFMT9f0SX6FT6wWWHcM4w/zh-cn_image_0000002370405452.png)

     
- 录制完成后点击录制的结果，分析Memory中各内存的增长趋势。      
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/ztd6ouCWTtSQJdCabvmslg/zh-cn_image_0000002404045177.png)

    
    
     []()[]()     
#### 内存类型说明
    
    
     
- FilePage Other：应用使用的ashmem（Anonymous Shared Memory，匿名共享内存）；
     
- GL：应用使用的GPU内存；
     
- Graph：应用使用的ION（内核内存管理器）内存。
    
    
如果这类内存发生增长，往往会导致卡死、花屏等较严重的问题，遇到这类问题，需要尽快修复，具体分析方法见[内存泄漏分析方法](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-leak-way#section728319329442)中的ashmem、ION内存泄漏分析方法。
