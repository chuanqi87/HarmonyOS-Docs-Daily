[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-coding-14)

[]()[]()  
# DevEco Studio上使用生成NAPI功能时， 提示“Failed to generate NAPI, check the napi_init.cpp file and try again. ”错误
 

问题现象
 
右键单击函数， 在弹出的菜单中依次选择 Generate... > NAPI， 生成胶水代码报错。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/kpz106SdQ1-gnVVxQHnumw/zh-cn_image_0000002624638354.png)
 
解决措施
 
检查napi_init.cpp文件的Init函数中是否初始化了napi_property_descriptor变量。没有初始化请添加napi_property_descriptor desc[] = {}; 然后重新生成NAPI。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/QKuz1co3SKeO4uW20sL4Sg/zh-cn_image_0000002654837759.png)
