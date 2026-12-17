[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-scenario-based-performance-test-12)

[]()[]()  
# 如何结合trace，分析卡顿率指标异常问题
 

下载并打开trace后，通过上报的Present ID字段搜索，可快速定位问题点。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/jsw03qDjSG6gjGk-WvmKPg/zh-cn_image_0000002624638878.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/l6P2agLKQgCGdU8hGrLqBg/zh-cn_image_0000002654838299.png)
 
上图中，99009这一帧在屏幕上持续了33ms，超出应持续的16.6ms，被统计为丢1帧。
