[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-toolkit-devtool-manual-installation)

[]()[]()  
# devtool工具手动安装
 

问题现象：
 
devtool工具安装失败，例如下图中的错误。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/1X72wOOVTfSnAoVACVhbbA/zh-cn_image_0000002825519563.png)
 
或者
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/6IGgsEa4TsavA0xLQTDs1A/zh-cn_image_0000002797159564.png)
 
解决措施：
 
手动安装devtool到指定缓存目录。参考ascf缓存目录：
 
win："C:\Users\你的用户名\AppData\Local\ascf-cache\Cache"
 
mac："/users/你的用户名/Library/caches/ascf-cache"
 
下面以Windows为例，首先随便新建一个文件夹，在当前的文件夹下安装devtool工具，安装命令如下：
 
```bash
npm install chrome-devtools-built@1.20253003.0
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/Ikr9byEBTKamto22MwRv-w/zh-cn_image_0000002796999624.png)
 
进入到"node_modules"目录中，将"chrome-devtools-built"文件夹重命名为"chrome-devtools"并复制到缓存目录下即可。
