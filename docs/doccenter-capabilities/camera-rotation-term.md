[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-term)

[]()[]()  
# 相机旋转角度的术语
 

在适配相机旋转角度中涉及设备方向、镜头角度、屏幕显示角度等多个术语，开发者可以了解相关概念，帮助理解框架的运作机制。
  
[]()[]()
#### 设备自然方向

设备自然方向指设备默认的使用方向，以手机为例，如图所示，手机的自然方向为竖屏且充电口向下。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/6qU1HFe0TzCCH-IL_8fC0w/zh-cn_image_0000002838484427.png)
 
  
[]()[]()
#### 屏幕显示方向

屏幕显示方向指当前用户视角下，设备正确的显示方向。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/1Duq-xbySxW_xuwCkuANvg/zh-cn_image_0000002810364500.png)
 
  
[]()[]()
#### 屏幕旋转角度

显示设备的屏幕顺时针旋转角度，简称为屏幕旋转角度，即设备从自然方向到当前方向的顺时针夹角。
 
如图所示，图示夹角即为屏幕旋转角度，可通过[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性)获取。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/lcoeTr9ORuaOX8h5kxGFZA/zh-cn_image_0000002838524397.png)
 
  
[]()[]()
#### 相机镜头安装角度

相机镜头安装角度指相机采集图像方向到设备自然方向在顺时针方向的夹角。
 
以手机为例，手机后置相机传感器是横屏安装的，当手机在竖屏方向使用后置相机镜头拍摄时，相机采集到的原始图像方向如图所示。
 
此时图像需要顺时针旋转90度，才能与设备自然方向保持一致，所以后置相机的镜头角度为90度。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/MPCdTiUhSSO7nTgNqcLtTg/zh-cn_image_0000002810524496.png)
 
而手机前置镜头，是朝向使用者的，当手机在竖屏方向使用前置相机镜头拍摄时，出图方向与后置出图方向互为镜像，如下图所示，前置相机的镜头角度为270度。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/ujZnNHWzQVWFy7em2_SfMg/zh-cn_image_0000002838484429.png)
 
  
[]()[]()
#### 预览旋转角度

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/Z-R3yQClSd-V0j_FA8qUDg/note_3.0-zh-cn.png) 
 
开发者可参考以下章节，了解框架实现的机制，在实际开发过程中，推荐通过接口[获取预览旋转角度](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-angle-adaptation#预览)。
  

 
在预览时，图像旋转角度与屏幕显示旋转角度相关。系统将以原始图像方向为基线，根据相机镜头角度和屏幕显示补偿角度，旋转图像。
 
计算公式：图像旋转角度=镜头安装角度+屏幕显示补偿角度，屏幕显示补偿角度的值与屏幕旋转角度相等。
 
以手机设备为例展示相机在预览下如何处理图像，计算的角度设置给系统侧，作用于直接送显场景，应用自绘制参考[应用自绘制预览角度处理](#应用自绘制预览角度处理)。
  


 | 设备和镜头方向  | 处理过程示意图 
  
 | 
设备条件：
 
手机竖屏、充电口向下。
 
使用后置相机拍摄。
 
可得：
 
- 后置相机镜头角度 = 90°
 
- 屏幕旋转角度= 0°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 0
 
- 图像预览旋转角度 = 90°+0° = 90°
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/kRqtEjgyRfuWMRO6tyorHQ/zh-cn_image_0000002810364502.png) 
 
 | 
设备条件：
 
手机横屏、充电口向左。
 
使用后置相机拍摄。
 
可得：
 
- 后置相机镜头角度 = 90°
 
- 屏幕旋转角度 = 90°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 1
 
- 图像预览旋转角度 = 90°+90° = 180°
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/SASmeMj_R4yfu8RN3vo_zg/zh-cn_image_0000002838524399.png) 
 
 | 
设备条件：
 
手机竖屏、充电口向上。
 
使用后置相机拍摄。
 
可得：
 
- 后置相机镜头角度 = 90°
 
- 屏幕旋转角度 = 180°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 2
 
- 图像预览旋转角度 = 90°+180° = 270°
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/3fLdmYGTRpm_o2oI43m-IA/zh-cn_image_0000002810524498.png) 
 
 | 
设备条件：
 
手机横屏、充电口向右。
 
使用后置相机拍摄。
 
可得：
 
- 后置相机镜头角度 = 90°
 
- 屏幕旋转角度 = 270°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 3
 
- 图像预览旋转角度 = 90°+270° = 0°
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/V74jS2S5Se29QUkR42Mcuw/zh-cn_image_0000002838484431.png) 
 
 | 
设备条件：
 
手机竖屏、充电口向下。
 
使用前置相机拍摄。
 
可得：
 
- 前置相机镜头角度 = 270°
 
- 前置相机镜像出图
 
- 屏幕旋转角度= 0°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 0
 
- 图像预览旋转角度 = 270°+0° = 270°
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/SCSzzeYkQ3Wl8e3rRgBOhw/zh-cn_image_0000002810364504.png) 
 
 | 
设备条件：
 
手机横屏、充电口向左。
 
使用前置相机拍摄。
 
可得：
 
- 前置相机镜头角度 = 270°
 
- 前置相机镜像出图
 
- 屏幕旋转角度 = 90°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 1
 
- 图像预览旋转角度 = 270°+90° =0°
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/K4lQROJuRNKxxX8JVneRvw/zh-cn_image_0000002838524401.png) 
 
 | 
设备条件：
 
手机竖屏、充电口向上。
 
使用前置相机拍摄。
 
可得：
 
- 前置相机镜头角度 = 270°
 
- 前置相机镜像出图
 
- 屏幕旋转角度 = 180°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 2
 
- 图像预览旋转角度 = 270°+180° = 90°
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/Afa82_Z6Tqu2LW6rexHupA/zh-cn_image_0000002810524500.png) 
 
 | 
设备条件：
 
手机横屏、充电口向右。
 
使用前置相机拍摄。
 
可得：
 
- 前置相机镜头角度 = 270°
 
- 前置相机镜像出图
 
- 屏幕旋转角度 = 270°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 3
 
- 图像预览旋转角度 = 270°+270° = 180°
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/XfvWwDElRiiWQc_zLZQo9g/zh-cn_image_0000002838484433.png) 
  
 
 
  
[]()[]()
#### 应用自绘制预览角度处理

应用自绘制场景是指应用获取图片后，通过libyuv、GL等图形处理库进行二次处理，生成新的图像数据并送到显示设备进行渲染绘制。
 
常见的实现方式是通过使用imageReceiver创建的回调流，应用层作为消费端，自行处理图片旋转等操作，以适应自绘制场景的预览角度需求。自绘制场景预览角度与[预览旋转角度](#预览旋转角度)中描述的场景存在细微差异。
 
主要差异体现在使用前置镜头拍摄预览的场景：
 

- 
自绘制场景可以按照[预览旋转角度](#预览旋转角度)中的图示方式，先根据镜头的安装角度进行旋转，随后进行镜像处理，最后再次旋转以适应屏幕角度。然而，这种方式包含多个步骤，较为繁琐，不被推荐。
  

- 
自绘制场景也可以采取先旋转再镜像的方式，这种方式需要考虑水平镜像和垂直镜像，具体的处理步骤如下图所示，代码实现可参考[自绘制场景预览角度的归一化处理](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-angle-adaptation#自绘制场景预览角度的归一化处理)。
  

  


 | 设备和镜头方向  | 处理过程示意图 
  
 | 
设备条件：
 
手机竖屏、充电口向下。
 
使用前置相机拍摄。
 
可得：
 
- 前置相机镜头角度 = 270°
 
- 前置相机镜像出图
 
- 屏幕旋转角度= 0°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 0
 
- 图像预览旋转角度 = 270°+0° = 270°
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/5XhMubSUTxeiA6Ymk_j8cQ/zh-cn_image_0000002810364506.png) 
 
 | 
设备条件：
 
手机横屏、充电口向左。
 
使用前置相机拍摄。
 
可得：
 
- 前置相机镜头角度 = 270°
 
- 前置相机镜像出图
 
- 屏幕旋转角度 = 90°，[Display.rotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-display#属性) = 1
 
- 图像预览旋转角度 = 270°+90° = 0°
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/hQuDLerPQem05Tuodw8Taw/zh-cn_image_0000002838524403.png) 
  
 
 
  
[]()[]()
#### 拍照/录像角度

在拍照、录像时，图像旋转角度与设备重力方向（即设备旋转角度）相关。
 

- 
使用后置相机拍摄时，图像旋转角度=[镜头安装角度](#相机镜头安装角度)+重力方向。
  

- 
使用前置相机拍摄时，图像旋转角度=[镜头安装角度](#相机镜头安装角度)-重力方向。
  

  


 | 设备和镜头方向  | 处理过程示意图 
  
 | 
设备条件：
 
手机横屏、充电口向左。
 
使用后置相机拍摄。
 
可得：
 
- 后置相机镜头角度 = 90°
 
- 设备旋转角度 = 90°
 
- 图像预览旋转角度 = 90°+90° = 180°
   | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/7xT3RKH6SSix7ILY5aSS_g/zh-cn_image_0000002810524502.png) 
  
 
 
应用需要监听[SensorId.GRAVITY](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-sensor#sensoronsensoridgravity9)事件，获取重力传感器在x、y、z三个方向上的数据，计算得出设备旋转角度，请参考[计算设备旋转角度](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-angle-adaptation#计算设备旋转角度)。
