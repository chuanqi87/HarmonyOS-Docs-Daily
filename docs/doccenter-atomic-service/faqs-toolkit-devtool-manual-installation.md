[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-toolkit-devtool-manual-installation)

[]()[]()  
# devtool工具手动安装
 

问题现象：
 
devtool工具安装失败，例如下图中的错误。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/-FOnlZ7ASpCS8OIYU4-tkw/zh-cn_image_0000002807143282.png)
 
或者
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/eiOZZ5-IQ76YbK_i6kHY_w/zh-cn_image_0000002807303216.png)
 
解决措施：
 
手动安装devtool到指定缓存目录。参考ascf缓存目录：
 
win："C:\Users\你的用户名\AppData\Local\ascf-cache\Cache"
 
mac："/users/你的用户名/Library/caches/ascf-cache"
 
下面以Windows为例，首先随便新建一个文件夹，在当前的文件夹下安装devtool工具，安装命令如下：
 
```bash
npm install chrome-devtools-built@1.20253003.0
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/2vu3SWmoQ8OFrVfDdS5g5A/zh-cn_image_0000002835422947.png)
 
进入到"node_modules"目录中，将"chrome-devtools-built"文件夹重命名为"chrome-devtools"并复制到缓存目录下即可。
