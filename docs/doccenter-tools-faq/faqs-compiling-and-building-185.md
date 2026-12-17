[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-185)

[]()[]()  
# 升级react-native-openharmony编译出错
 

问题现象
 
升级react-native-openharmony编译出错，类似如下报错：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/8yfMX1bJSsmATrXel5jEyQ/zh-cn_image_0000002624638608.png)
 
问题原因
 
旧版本的react-native-openharmony缓存还在,导致某些链接找不到。
 
解决措施
 
删除要编译的模块根目录下的.cxx和build目录,然后重新触发编译。
