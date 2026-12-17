[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-test-3)

[]()[]()  
# 运行测试用例时，结果树始终处于加载状态
 

问题现象
 
如果多个模块（如entry和feature模块）同时依赖HSP，在设备上先运行entry和HSP模块，再执行feature模块下的测试用例时，任务结果树会一直处于加载状态，无法正常完成。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/YiynYMUVR7yHSAQUQP4w4Q/zh-cn_image_0000002654838137.png)
 
解决措施
 

- 打开非entry模块的ohosTest/ets/testrunner/OpenHarmonyTestRunner.ts文件。

- 在lMonitor与want中分别增加moduleName字段，该字段用于指定当前模块的名称（即该模块下的module.json5文件中module字段下name的值）。示例代码如下：


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/5VfPCHo7RdupmKzBPFW44Q/zh-cn_image_0000002624478818.png)
