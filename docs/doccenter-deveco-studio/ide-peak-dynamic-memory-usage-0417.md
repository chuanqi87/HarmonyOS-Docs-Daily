[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-peak-dynamic-memory-usage-0417)

[]()[]()  
# 动态内存峰值占用
 

[]()[]()
#### 规则详情

应用/元服务完成操作后，各类应用在后台的内存占用峰值应≤1300MB；应用完成操作后切换到后台，静置3min以后采集内存占用。
 
 
[]()[]()
#### 检测逻辑


- 执行hdc shell。

- 执行hidumper --mem <进程pid>命令，获取如图Pss字段。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/5UCN2SdLR_KZ503HapnDnw/zh-cn_image_0000002792863758.png)
 
 
[]()[]()
#### 计算逻辑

执行多轮测试，取最大Pss值为内存占用峰值，内存占用须小于1300MB。
