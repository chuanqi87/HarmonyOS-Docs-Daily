[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arengine-faq-3)

[]()[]()  
# 反光、光线暗或者弱纹理场景（输入图像颜色变化小）下无法识别平面
 
 
[]()[]()
#### 现象描述

使用环境跟踪能力时，如果输入图像中有反光、光线暗、有弱纹理（输入图像颜色变化小），识别到的点云数量会变少甚至没有，出平面时间也会变长或无法生成平面。
 

- 
反光：镜面，光滑的大理石地板等
 
图1 镜面
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/_WcOTUNETR2FMb4P4hLSHw/zh-cn_image_0000002821757615.jpg)
  

- 
光线暗：夜晚的路面或摄像头遮挡等。
 
图2 夜晚的路面
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/5orCTFCHTD6I7y1dWC8-Lw/zh-cn_image_0000002793037678.jpg)
  

- 
弱纹理：如单色柜子、单色桌面和墙面等。
 
图3 墙面
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/of3A402sTWyLd8ic4hk5PA/zh-cn_image_0000002792877708.jpg)
  
图4 纯色的桌面
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/_9kRmwDITR2LBIyvTfBjXw/zh-cn_image_0000002821837615.jpg)
  

 
  
[]()[]()
#### 可能原因

AR Engine通过输入的图像数据进行平面上特征点的计算，如果输入图像数据中存在反光、光线暗和弱纹理，AR Engine计算后只能得到很少的点，而平面根据识别到的点云生成，因此会导致平面出现缓慢或无法出现的现象。
 
  
[]()[]()
#### 处理步骤

建议应用在持续无法获取点云或平面数据时，提示用户移动相机，避免画面中持续出现反光、光线暗或弱纹理。
