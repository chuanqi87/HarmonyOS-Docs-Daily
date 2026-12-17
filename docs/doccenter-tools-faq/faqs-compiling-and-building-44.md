[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-44)

[]()[]()  
# 编译时DevEco Studio提示Signing material error
 

问题现象
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/Qeut_u45QMOzJZOHxSOjWg/zh-cn_image_0000002654797871.png)
 
解决措施
 
删除C盘用户路径下 .hvigor 文件夹中的 meta 文件，然后重新签名并编译。
