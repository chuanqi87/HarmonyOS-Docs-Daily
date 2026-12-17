[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-peak-background-cpu-usage-0420)

[]()[]()  
# 后台CPU占用峰值
 

[]()[]()
#### 规则详情

应用/元服务后台CPU占用峰值：应用/元服务切换到后台等待3min后，开始采集3min内CPU Load < 5%。
 
 
[]()[]()
#### 检测逻辑


- 执行hdc shell。

- 执行hidumper --cpuusage <进程pid>命令，获取总的CPU使用率。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/gC9GbKNHQfiz63eYqIWaBA/zh-cn_image_0000002808766567.png)
 
 
[]()[]()
#### 计算逻辑

执行多轮测试，取最大值为CPU占用峰值，CPU占用率须小于5%。
