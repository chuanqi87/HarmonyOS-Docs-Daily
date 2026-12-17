[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-plugin-hot-reload)

[]()[]()  
# 在DevEco Studio无法开启热重载功能
 

问题现象：
 
“选择运行/调试配置（Select Run/Debug Configuration）”菜单中选择 ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/FMPblNSeRYi54Uz4t0wz7w/zh-cn_image_0000002807143280.png) 标志的entry，按钮数量没有变化（热重载模式只会保留启动![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/GIuSzxqrS-uf3wDT2uM0_g/zh-cn_image_0000002807303214.png)和停止![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/Ph3-2aPqTrCqDrvhAWXLtg/zh-cn_image_0000002835422945.png)按钮）。
 
可能原因：
 
ASCF Plugin版本低于最低依赖版本要求。
 
解决措施：
 
请将ASCF Plugin版本升级至1.0.4.200以上，方法请参考：[自动升级ASCF Plugin](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-plugin#自动升级ascf-plugin)。
