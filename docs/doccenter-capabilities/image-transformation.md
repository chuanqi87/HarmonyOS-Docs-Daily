[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/image-transformation)

[]()[]()   
# 使用PixelMap完成图像变换
   
    
图片处理指对PixelMap进行相关的操作，如获取图片信息、裁剪、缩放、偏移、旋转、翻转、设置透明度、读写像素数据等。图片处理主要包括图像变换、[位图操作](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/image-pixelmap-operation)，本文介绍图像变换。
    
     []()[]()     
#### 开发步骤
     
图像变换相关API的详细介绍请参见[Interface (PixelMap)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-pixelmap)。
     
      
-        
完成[图片解码](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/image-decoding)，获取PixelMap对象。
      
      
-        
获取图片信息。
       
```TypeScript
// 获取图片大小。
await this.pixelMap.getImageInfo().then((info: image.ImageInfo) => {
  this.imageInfo = info;
  Logger.info('Image width: ', info.size.width.toString());
  Logger.info('Image height: ', info.size.height.toString());
}).catch((err: BusinessError) => {
  Logger.error('Failed to obtain the image pixel map information. The error is: ', String(err));
});
```
      
      
-        
进行图像变换操作。
       
原图：
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/aXm3U3CrTm2dXGI3Nm-r1A/zh-cn_image_0000002810364514.jpeg)
       
        
-          
裁剪
         
```TypeScript
const imageInfo = this.pixelMap.getImageInfoSync();
const cropWidth = Math.min(400, imageInfo.size.width); // 原图宽度小于400时防止裁剪区域超出范围。
const cropHeight = Math.min(400, imageInfo.size.height); // 原图高度小于400时防止裁剪区域超出范围。
// x：裁剪起始点横坐标0。
// y：裁剪起始点纵坐标0。
// width：原图宽度不小于400时，裁剪宽度400，方向为从左到右（裁剪后的图片宽度为400）。
// height：原图高度不小于400时，裁剪高度400，方向为从上往下（裁剪后的图片高度为400）。
this.pixelMap.crop({ x: 0, y: 0, size: { width: cropWidth, height: cropHeight } }).then(() => {
  // ...
});
```
         
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/vD3yFhrnTzG0Ox8boavDCA/zh-cn_image_0000002838524411.jpeg)
        
        
-          
缩放
         
```TypeScript
// 宽为原来的0.5倍。
// 高为原来的0.5倍。
this.pixelMap.scale(0.5, 0.5).then(() => {
  // ...
});
```
         
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/zLg4fgWgSKqYNzZwnFX7vQ/zh-cn_image_0000002810524510.jpeg)
        
        
-          
平移
         
```TypeScript
// 向右平移100像素并向下平移100像素。
this.pixelMap.translate(100, 100).then(() => {
  // ...
});
```
         
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/y92Yx6_-TciqAVoGiDxYnA/zh-cn_image_0000002838484443.jpeg)
        
        
-          
旋转
         
```TypeScript
// 顺时针旋转90°。
this.pixelMap.rotate(90).then(() => {
  // ...
});
```
         
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/0QVxACncRJyKNcyBIT24tQ/zh-cn_image_0000002810364516.jpeg)
        
        
-          
翻转
         
```TypeScript
// 垂直翻转。
this.pixelMap.flip(false, true).then(() => {
  // ...
});
```
         
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/UEBrVZicQUiusGtVFKAdYw/zh-cn_image_0000002838524413.jpeg)
         
```TypeScript
// 水平翻转。
this.pixelMap.flip(true, false).then(() => {
  // ...
});
```
         
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/U4dKTCuSQfaoYiOh--Y3TA/zh-cn_image_0000002810524512.jpeg)
        
        
-          
透明度
         
```TypeScript
// 将所有像素的透明度改为0.5。
this.pixelMap.opacity(0.5).then(() => {
  // ...
});
```
         
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/K5lIOpXSQH6RS0LtsNZvfw/zh-cn_image_0000002838484445.png)
