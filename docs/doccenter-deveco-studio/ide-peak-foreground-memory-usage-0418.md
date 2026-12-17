[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-peak-foreground-memory-usage-0418)

[]()[]()  
# 前台场景内存峰值占用
 

[]()[]()
#### 规则详情

应用/元服务前台场景峰值内存占用：应用在前台且亮屏使用过程的内存占用应≤1500MB。
 
 
[]()[]()
#### 检测逻辑


- 执行hdc shell。

- 执行hidumper --mem <进程pid>命令，获取如图Pss字段。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/JKD9dlckS3y4ANzbpRqkYA/zh-cn_image_0000002793022480.png)
 
 
[]()[]()
#### 计算逻辑

执行多轮测试，取最大Pss值为占用峰值，内存占用小于1500MB。
