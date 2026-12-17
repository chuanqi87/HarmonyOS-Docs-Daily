[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/reusable-runtime-state-design)

[]()[]()  
# 方案设计
 

运行态可分可合开发，不需要将元服务相同的功能代码复用到应用中，所以建议应用和元服务可以创建不同的工程进行开发。应用/元服务需要通过系统提供的嵌入式运行元服务的能力，实现将元服务的页面嵌入到应用/元服务中运行，完成对元服务的功能复用。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/AsUm-lA6RtmymhQeDShY8g/zh-cn_image_0000002780691800.png)
