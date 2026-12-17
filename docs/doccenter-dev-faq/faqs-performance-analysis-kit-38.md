[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-analysis-kit-38)

[]()[]()  
# 如何解决hdc server和client版本不一致的问题
 

问题现象
 
hdc.log 中的报错信息为“Daemon Session Handshake failed”。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/bSTwWw8DSDegMmFysamQJg/zh-cn_image_0000002624476472.png)
 
解决措施
 

- 通过以下命令检查server和client的版本是否匹配。
[]()[]()hdc checkserver
 

- 执行以下命令，终止其他版本的服务器。
[]()[]()hdc kill
