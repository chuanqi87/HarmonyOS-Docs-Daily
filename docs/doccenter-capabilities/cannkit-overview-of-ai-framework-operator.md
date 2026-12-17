[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-overview-of-ai-framework-operator)

[]()[]()  
# AI框架算子适配概述
 

本章节内容介绍AI框架调用自定义算子的方法。如下图所示，PyTorch和TensorFlow仅支持图模式。
 
AI框架调用时，除了需要提供DDK框架调用时需要的代码实现文件，还需要对插件进行适配开发。下文仅展示通过ONNX框架进行算子适配，TensorFlow框架开发流程与ONNX框架开发流程一致。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/CxoEx3WpRly-XT0q069Oxw/zh-cn_image_0000002805986816.png)
