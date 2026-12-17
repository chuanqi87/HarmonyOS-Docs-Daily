[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-style)

[]()[]()   
# 显示自定义地图
   
    
     []()[]()     
#### 场景介绍
     
本章节将向您介绍如何在应用中添加自定义样式的地图。
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/gcxEew-3TmWX9rir5zLkbQ/zh-cn_image_0000002834466211.jpg)
    
    
     []()[]()     
#### 接口说明
     
自定义样式功能主要由[CustomMapStyleOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#custommapstyleoptions)、[setCustomMapStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#setcustommapstyle)提供，更多接口及使用方法请参见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#setcustommapstyle)。
     
      
               
          | 接口名          | 描述        
                      
          | [CustomMapStyleOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#custommapstyleoptions)          | 自定义样式参数。        
        
          | [setCustomMapStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#setcustommapstyle)(customMapStyleOptions: [mapCommon.CustomMapStyleOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#custommapstyleoptions)): Promise<void>          | 将地图样式修改为自定义样式。        
             
     
    
    
     []()[]()     
#### 开发步骤
     
Map Kit提供两种方法设置自定义地图样式：
     
      
-        
设置样式ID：使用[Petal Maps Studio](https://developer.petalmaps.com/console/studio/)管理地图样式，并使用样式ID将它们链接到您的地图上。您可以在[Petal Maps Studio](https://developer.petalmaps.com/console/studio/)上创建新样式，或导入现有样式定义。样式一旦发布，使用此样式的应用都会自动应用新样式。
      
      
-        
设置样式内容：通过传入自定义JSON更改地图样式，JSON的定义参见[样式参考](#样式参考)。
      
     
    
    
     []()[]()     
#### [h2]设置样式ID
     
      
-        
导入相关模块。
       
```typescript
import { MapComponent, mapCommon, map } from '@kit.MapKit';
import { AsyncCallback, BusinessError } from '@kit.BasicServicesKit';
```
      
      
-        
创建样式ID。
       
a.登录[Petal Maps Studio](https://developer.petalmaps.com/console/studio/)。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/-5CSqWVbRoWvECc553B38A/zh-cn_image_0000002806146458.png)
       
b.点击“Create map”创建自定义样式。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/F0wP3r7WT5CgGtrbToJGZA/zh-cn_image_0000002834386217.png)
       
c.导入JSON样式文件，点击“Import”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/iODuAHHHQ6acUxu4zQne2A/zh-cn_image_0000002805986530.png)
       
d.在编辑器里修改样式。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/bIM9egmlSIuBP_QYWGdZ8g/zh-cn_image_0000002834466213.png)
       
e.点击“SAVE”生成预览ID，预览ID在编辑样式时会重新生成，您可以通过预览ID测试样式效果。点击“PUBLISH”发布生成样式ID，样式ID是唯一ID，一旦发布生效不会变化。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/bvYG9NruSXao5TcdRoUrig/zh-cn_image_0000002806146460.png)
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/j4hPkjR1QJygi0T792yFng/zh-cn_image_0000002834386219.png)
      
      
-        
Map Kit提供两种方法设置样式ID：
       
        
-          
在创建地图后设置样式ID
         
```TypeScript
@Entry
@Component
struct MapStyleDemo {
  // ...
  private TAG = 'MapStyleDemo';
  private mapOptions?: mapCommon.MapOptions;
  private mapController?: map.MapComponentController;
  private callback?: AsyncCallback<map.MapComponentController>;

  aboutToAppear(): void {
    // 地图初始化参数
    this.mapOptions = {
      position: {
        target: {
          latitude: 31.984410259206815,
          longitude: 118.76625379397866
        },
        zoom: 15
      }
    };
    this.callback = async (err, mapController) => {
      if (!err) {
        this.mapController = mapController;
        // 自定义样式参数，styleId需要替换为您自己的样式ID或者预览ID，样式ID或者预览ID可在Petal Maps Studio平台上创建
        let param: mapCommon.CustomMapStyleOptions = {
          styleId: 'XXX'
        };
        // 设置自定义样式
        try {
          await this.mapController.setCustomMapStyle(param);
          console.info(this.TAG + `setCustomMapStyle OK`);
        } catch (error) {
          console.error(this.TAG + `Failed to set CustomMapStyle, code is：${error.code}, message is
          ${error.message}`);
        }
      } else {
        console.error(`Failed to initialize the map, code is：${err.code}, message is ${err.message}`);
      }
    };
  }

  build() {
    // ...
      Stack() {
        // 调用MapComponent组件初始化地图
        Column() {
          MapComponent({ mapOptions: this.mapOptions, mapCallback: this.callback });
        }.width('100%')
      }.height('100%')
    // ...
  }
}
```
        
        
-          
在初始化地图时设置样式ID
         
```TypeScript
@Entry
@Component
struct MapStyleDemo {
  // ...
  private TAG = 'MapStyleDemo';
  private mapOptions?: mapCommon.MapOptions;
  private mapController?: map.MapComponentController;
  private callback?: AsyncCallback<map.MapComponentController>;

  aboutToAppear(): void {
    // 地图初始化参数
    this.mapOptions = {
      position: {
        target: {
          latitude: 31.984410259206815,
          longitude: 118.76625379397866
        },
        zoom: 15
      }
    };
    this.callback = async (err, mapController) => {
      if (!err) {
        this.mapController = mapController;
        // 自定义样式参数，styleId需要替换为您自己的样式ID或者预览ID，样式ID或者预览ID可在Petal Maps Studio平台上创建
        let param: mapCommon.CustomMapStyleOptions = {
          styleId: 'XXX'
        };
        // 设置自定义样式
        try {
          await this.mapController.setCustomMapStyle(param);
          console.info(this.TAG + `setCustomMapStyle OK`);
        } catch (error) {
          console.error(this.TAG + `Failed to set CustomMapStyle, code is：${error.code}, message is
          ${error.message}`);
        }
      } else {
        console.error(`Failed to initialize the map, code is：${err.code}, message is ${err.message}`);
      }
    };
  }

  build() {
    // ...
      Stack() {
        // 调用MapComponent组件初始化地图
        Column() {
          MapComponent({ mapOptions: this.mapOptions, mapCallback: this.callback });
        }.width('100%')
      }.height('100%')

      // ...
  }
}
```
         
设置样式ID之后效果如下：
         
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/wRYdxqssRxuCrfkhJU1bjA/zh-cn_image_0000002805986532.jpg)
        
       
      
     
    
    
     []()[]()     
#### [h2]设置样式内容
     
      
-        
导入相关模块。
       
```typescript
import { MapComponent, mapCommon, map } from '@kit.MapKit';
import { AsyncCallback } from '@kit.BasicServicesKit';
```
      
      
-        
设置样式内容。
       
```TypeScript
@Entry
@Component
struct MapStyleDemo {
  // ...
  private mapOptions?: mapCommon.MapOptions;
  private mapController?: map.MapComponentController;
  private callback?: AsyncCallback<map.MapComponentController>;

  aboutToAppear(): void {
    // 地图初始化参数
    this.mapOptions = {
      position: {
        target: {
          latitude: 31.984410259206815,
          longitude: 118.76625379397866
        },
        zoom: 15
      }
    };
    this.callback = async (err, mapController) => {
      if (!err) {
        this.mapController = mapController;
        // 自定义样式参数
        let param: mapCommon.CustomMapStyleOptions = {
          styleContent: `[{
                   'mapFeature': 'landcover.natural',
                   'options': 'geometry.fill',
                   'paint': {
                       'color': '#8FBC8F'
                   }},
                   {
                  'mapFeature': 'water',
                  'options': 'geometry.fill',
                  'paint': {
                      'color': '#4682B4'
                  }}]`
        };
        // 设置自定义样式
        await this.mapController.setCustomMapStyle(param);
      } else {
        console.error(`Failed to initialize the map, code is：${err.code}, message is ${err.message}`);
      }
    };
  }

  build() {
    // ...
      Stack() {
        // 调用MapComponent组件初始化地图
        Column() {
          MapComponent({ mapOptions: this.mapOptions, mapCallback: this.callback });
        }.width('100%')
      }.height('100%')

      // ...
  }
}
```
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/rw1EHtybS9-W9Hot_9blXQ/zh-cn_image_0000002834466215.jpg)
      
     
    
    
     []()[]()     
#### [h2]样式参考
     
自定义地图样式JSON内容通过下列4个元素来定义地图样式：
     
      
-        
mapFeature：地图要素
      
      
-        
options：元素选项
       
        
- geometry.fill：几何填充
        
- geometry.stroke：几何描边
        
- geometry.icon：几何图标
        
- labels.text.fill：文本填充
        
- labels.text.stroke：文本描边
       
      
      
-        
paint：绘制属性
       
        
- color：颜色，16进制颜色，例如“#FFFF00”
        
- weight：线条宽度。整型值，[1, 24]，默认为1，大于1表示加宽
        
- icon-type：图标类型，目前支持night、simple、standard
       
      
      
-        
visibility：可见属性，默认为可见
       
        
- true：可见
        
- false：不可见
       
      
     
     
下列各表将向您展示支持修改的地图元素。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/gPgt6rpYQZCB6dJq71FfPg/note_3.0-zh-cn.png)       
       
        
- 图标类型icon-type支持范围为：standard/night/simple。
       
      
     
     
      
-        
All
       
All代表全部，即所有类别的集合，支持能力范围同其他所有列表，All仅可调整visibility（可见属性）。
      
      
-        
Administrative
       
        
                   
            |             
元素类型
            
Feature type
                       |             
填充颜色
            
Geometry.
            
fill.
            
color
                       |             
填充宽度
            
Geometry.
            
fill.
            
weight
                       |             
描边颜色
            
Geometry.
            
stroke.
            
color
                       |             
描边宽度
            
Geometry.
            
stroke.
            
weight
                       |             
填充颜色
            
Labels.
            
fill.
            
color
                       |             
文本大小
            
Labels.
            
fill.
            
weight
                       |             
描边颜色
            
Labels.
            
stroke.
            
color
                       |             
描边大小
            
Labels.
            
stroke.
            
weight
                       |             
图标类型
            
Icon.
            
icon-type
                     
                            
            |             
Capital
            
首都
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/Q_Oiwv1xTlmXx1AUz8KAjg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/k1r3WR9BRo6xALSLlqUmGA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/3pXiz18vQ-KG8umghQ7Prg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/tWqmpnbQSZKTFaGY10Q6Ow/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/3sUcLIKeT2utolQdMGONSw/zh-cn_image_0000002806146462.png)          
          
            |             
Country
            
国家
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/wZBKQivmQqmDbOEghbB6jw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/oGAFtimGTe2HoNr25hcvfg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/L7308PazSIekBpcxRck8hQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/OY_KWPs8TMq8V7vQsr19og/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/lHRtKh0TQQ6fVZjJ4tUe2w/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/JrC4tL6bQSa69gU80LPrXw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/_kKzJEYiSfO0wIgWnxJrvw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/pvzXeAO5TQ6KDtlv9CGpDw/zh-cn_image_0000002806146462.png)            | -          
          
            |             
District
            
区/县
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/gjhV5NRWTVSZcCsEF1yOng/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/dyYmI5EVSgSHkDC_J9V_ZA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/2NGfAtEvSqmK08E5YB2IPw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/INRb8RZYQle5CKiZCBb9mw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/o_yxNeYXTOWwZ-AsXFM_Mw/zh-cn_image_0000002806146462.png)          
          
            |             
Locality
            
乡村、城镇
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/Ww_xfiVDTmSKPfI_XCyLbA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/i-6i2YmrTwCJ-ThIVkU8Eg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/eImvLLilQRKOFM2E9w8y2g/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/Wh9jtIZNSrWc1ArGQY6rsQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/8ZMJma1jQ3ek-WHZeaEQlw/zh-cn_image_0000002806146462.png)          
          
            |             
Major-city
            
1-4级城市
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/vtXYM9FaQEKFEQd59-K_Zg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/NPv0ABRXRdmHrrgTLYc-pA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/an6SYY_OSmW-tvc51mQZgw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/LJylhUIBThu057I2bkqJgg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/HL0efkBxRbqTRTTpuU2Ssg/zh-cn_image_0000002806146462.png)          
          
            |             
Province
            
省
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/2wp954CtSyebPdFazIm1oA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/WzbRYBT4RQKjzEcJggNZ0A/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/zI8s863NQVG4uvhl0HBB2Q/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/5Fi8H8eUTWekXF0JGBTd4A/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/mWG1za45R8CbjVSH0N9XYA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/9QZXUpoBQq6ox8tiWYuIrQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/WC5rFgpoTc-VV6f4fpPJZA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/K9ibvOQ_SoGtvHmfNYmVTw/zh-cn_image_0000002806146462.png)            | -          
                 
       
      
      
-        
Landcover
       
        
                   
            |             
元素类型
            
Feature type
                       |             
填充颜色
            
Geometry.
            
fill.
            
color
                       |             
描边颜色
            
Geometry.
            
stroke.
            
color
                       |             
填充颜色
            
Labels.
            
fill.
            
color
                       |             
文本大小
            
Labels.
            
fill.
            
weight
                       |             
描边颜色
            
Labels.
            
stroke.
            
color
                       |             
描边大小
            
Labels.
            
stroke.
            
weight
                     
                            
            |             
Attraction
            
游乐场、动植物园等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/13XSUWLSQCmgwX5CApFK-A/zh-cn_image_0000002806146462.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/e4MsPReBTAu72z0vbM9bjg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/XJZg5EN1S0yiyhUJhCyW3w/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/Rk7MiJAPRASu156aPLyzcw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/l9oPthI_TZSvA0RVdIeAoA/zh-cn_image_0000002806146462.png)          
          
            |             
Business
            
购物中心、商业区等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/0kk8aJPpTSeXC2-rPNj5PA/zh-cn_image_0000002806146462.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/xJPDPQY9QvORLnS-EkBLZA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/MDp1mTQ_Rv26-Ly5wv0eVA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/La55d6ffR8KhwxmZEAiBlQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/4VLTIJdCTSG4BrSjwfJ5qA/zh-cn_image_0000002806146462.png)          
          
            |             
College
            
学校
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/aoRqdJDmTeqIPss7nuZbOg/zh-cn_image_0000002806146462.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/dUzNN39CTTO_GTwErqnMdg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/FfLyJcJ7T923FyE61fksPA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/1Y9mBEdpQDCdneQ8LJkfZA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/PgQTnCI8SWieu3gpCLzdww/zh-cn_image_0000002806146462.png)          
          
            |             
Hospital
            
医院
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/o82P6LdlRfKNRuamGV_yIQ/zh-cn_image_0000002806146462.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/YEzoaFS3SRiqjkAkd0TETg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/-7EIH0sNSkmiwhqJFHq5wA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/PSKr0hPtS3mSwfbTG8_k4w/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/RUWU_eSqR22y86q9NFEgJA/zh-cn_image_0000002806146462.png)          
          
            |             
Human-made
            
聚集区、小区、工业区、监狱地面等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/y4AMiebJTbS-HRt-wtcC0g/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/A7CA56IKSmufVCvdOOPDNQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/brCUbsBAS8OA11KvaZokmQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/mw-pLF3-SHGj2dVDlMi3nw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/EROHvk2yTJ-lnWaFR7k8Hw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/OnrT3oOAQKmDq41mDjzJ2w/zh-cn_image_0000002806146462.png)          
          
            |             
Human-made
            
建筑物
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/McS6-FzQTWa5Y_h-cfqRXA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/ZW1o6sCjRgyZHCvThQ7LXA/zh-cn_image_0000002806146462.png)            | -            | -            | -            | -          
          
            |             
Natural
            
陆地、岛屿、海滩、冰川等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/KgipC4PURfCuGBoO0TZrOg/zh-cn_image_0000002806146462.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/q3RMGj4aToeJJj3UXpJBYg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/LKoKigvgRFSroxA26fch1w/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/qzmI4ijtQFm6yvqKBC-zKw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/xG9NCZ6uSvCKzvpwRNpb0Q/zh-cn_image_0000002806146462.png)          
          
            |             
Parkland
            
森林、公园、荒地、高尔夫球场等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/6QiOynYNSm621HIYE5bpxg/zh-cn_image_0000002806146462.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/D6m9YWVaTZSvmLdRA-HlTQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/iSltu_o8ToCZTgbLzgheqQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/vRuVe-70Q0m6i6-hXc7JIQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/xMhVSwb-QVWnW6_8zwLr7Q/zh-cn_image_0000002806146462.png)          
                 
       
      
      
-        
Poi
       
        
                   
            |             
元素类型
            
Feature type
                       |             
填充颜色
            
Labels.
            
fill.
            
color
                       |             
文本大小
            
Labels.
            
fill.
            
weight
                       |             
描边颜色
            
Labels.
            
stroke.
            
color
                       |             
描边大小
            
Labels.
            
stroke.
            
weight
                       |             
图标类型
            
Icon.
            
icon-type
                     
                            
            |             
Airport
            
飞机场
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/15xkz78kRk2l51aCupcLxw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/LxddMZ9jQQ62c1LwemPJ8A/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/Xe9pe0lpTaegDO2WYuYJcg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/3YvyX711TvWRwIKvX8ZcDA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/i6dTPryrTQOBayNJEkOQkA/zh-cn_image_0000002806146462.png)          
          
            |             
Automotive
            
汽修、充电桩、洗车等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/06UZGi25Q62MhQ7DnMmF_g/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/qP5dzUNoRkuXcAVZ6a60wQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/pFNIzeFuTuGzyP3Uy9eeEg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/zQl2fccrTeWRB7Rp3P0TgQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/5G3m5MheTDiBxSaPktr2hQ/zh-cn_image_0000002806146462.png)          
          
            |             
Beauty
            
美容中心
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/NLZpnXW0REaP6IYAbi1NLw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/Tjhpqb_VTduMp4D6OdbF7Q/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/G2VoURJ3RTSmbLPWbwNLmA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/GUvXb0mkQ-m20y-rEgcc-Q/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/HuAU2IBTSBqJDPvBISc6BA/zh-cn_image_0000002806146462.png)          
          
            |             
Business
            
公司、商业楼等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/RcM4USbRTrOd2YGgW21Gpg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/_zBi-4wTQ4GwQbUYAj1YnA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/uGIdFC0jTR2twawhxiQRhw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/X5xm54sETSmMICQ88whLag/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/8TF5aGbNSaKFZ3KnAMh2Hg/zh-cn_image_0000002806146462.png)          
          
            |             
Eating&drinking
            
饮食快餐
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/pDXZmV-HSdikThvfQb1ypw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/AYV2HIWMTpiKLv5mu86g3Q/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/KhaU5QFITW-tExnWfW4KzA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/hji1P_zoR6CSddwRGb2-Qg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/owWyihbfQNal9BSmrL5P0g/zh-cn_image_0000002806146462.png)          
          
            |             
Health-care
            
医院、诊所、药店等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/J1ow4sMYRB-Ud3vadFbg-Q/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/7VDOCZLFRYWzcMf1NxJIXA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/3QqJKxfBTWewJYDXdIWJ6w/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/0-T3j0DbQvqF_WMFpzl_nQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/3ehsti3sR3GjScP1pQaHFg/zh-cn_image_0000002806146462.png)          
          
            |             
Leisure
            
休闲娱乐
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/PpLYPRRpSwO99jyuasCVQA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/pDKy0pHvTtC2JgJHXI9-Dw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/75bMQ_3KQ5aKZhrqCIQeXw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/zaafgoP2RRuOqH-nlCLUsA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/TpGz5H__SoCCmjMSZMKQ6g/zh-cn_image_0000002806146462.png)          
          
            |             
Lodging
            
酒店、住宿点
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/wAVopKftSSGmrBCy43RhFw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/y1oesVrjT1W2rFnDJt_Zmg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/HSVBbmLsQlyvJc-uNlMTWg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/H4iIRBHaRBOuZnWmuVzmAg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/CzTBOib4S1qXpDxd3lc-dg/zh-cn_image_0000002806146462.png)          
          
            |             
Miscellaneous
            
自然地物
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/JFZrn3aARcGrAcOAO9r12Q/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/AhhF89R1QpO-SNK7Tdo3Gw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/JFHnlS5hRQeZ4uoBtijuIg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/n2Jb2YOXS92OQu-cmjyUDA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/SQzeIgrdTOiL_gLFT0iPkw/zh-cn_image_0000002806146462.png)          
          
            |             
Natural
            
山峰、森林等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/A3oRIeDkS4OtPkJ3VSzknQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/qhVMurKmTEOSPXNioWReAA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/lVA2lxUFQwa7bYWnhgxaGA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/uxpO2eyiTTyNd_H_ExXYew/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/Yt18C7EnRVSoIpOt4tq91g/zh-cn_image_0000002806146462.png)          
          
            |             
Public-service
            
医院、诊所、药店等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/9oc50k2qRBehd9Di0SbJ-g/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/yWsGWsUcTkCbMZSkRk3HCg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/zKKX1C-6SAiIuPmRkVDJYw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/pEhgFxSmTQCdQQz66It7CQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/IfiEGhMtTAWxALpGd-yQlw/zh-cn_image_0000002806146462.png)          
          
            |             
Railway
            
铁路
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/OwUi6geeT_ijn8SsApwBMA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/0c6WjJeDQq2ZwqyG2zi0yQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/LjYCnfJPRsaZwvmnQb6x9g/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/j1qLPKbCRqqtWIAofngwAw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/8qwA5JfuQOm02yesbFzAqQ/zh-cn_image_0000002806146462.png)          
          
            |             
Shopping
            
购物中心、市场等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/T4JIsIUnQZSEXWC4Wj028g/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/jfQ7Oj_GTS-vtqRc9_NdXw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/IVUK6pXmTomELqsm--rd9g/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/XaNM_pJESH-KxYPbWtocRA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/KnSZxRqWREuG1yM5wK3R0A/zh-cn_image_0000002806146462.png)          
          
            |             
Sports-outdoor
            
户外运动、爬山、骑车等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/IgW12cuAQtGn6r-KiXbl-w/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/0P0v8PWkRpq7lNhMr7AN3A/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/7MAIBwktSMyFpEcEh6QeAA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/_dnUPe6cTseOefseA9NFmg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/ofXhmmWcRD6FDCuZCmTW6g/zh-cn_image_0000002806146462.png)          
          
            |             
Tourism
            
旅游景点、历史遗迹、教堂等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/KS4IKnIhSYq6jlSWyotDCA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/9dc7FbQgSV-6rjekCrZZUQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/GoLPG2bqTwSHIft4yoMwIg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/oc9SXbSkRzCKhT9DnCOSEg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/SRyKBABJQlmZV9UapcHDIg/zh-cn_image_0000002806146462.png)          
                 
       
      
      
-        
Road
       
        
                   
            |             
元素类型
            
Feature type
                       |             
填充颜色
            
Geometry.
            
fill.
            
color
                       |             
填充宽度
            
Geometry.
            
fill.
            
weight
                       |             
描边颜色
            
Geometry.
            
stroke.
            
color
                       |             
描边宽度
            
Geometry.
            
stroke.
            
weight
                       |             
填充颜色
            
Labels.
            
fill.
            
color
                       |             
文本大小
            
Labels.
            
fill.
            
weight
                       |             
描边颜色
            
Labels.
            
stroke.
            
color
                       |             
描边大小
            
Labels.
            
stroke.
            
weight
                       |             
图标类型
            
Icon.
            
icon-type
                     
                            
            |             
City-arterial
            
城市主干道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/jdX1l-LER1G1ZwSl0VjZOA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/X7sYDZB-Q6-bXGywqrbP-Q/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/5Z_3eCorTxGRoNhJKSpO7Q/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/rexDb0YHQYaB3LnAE4GNCQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/YGNYWRj5SYeTi7jZLp2ltQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/4jzrgrHDQXqqwuKtHJkFdg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/CcEUurSHQwuQgzGnhoytgQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/zl8ahKvtS-erh0KtUN3hAQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/EsDnakK6SemAPZU52IJoaA/zh-cn_image_0000002806146462.png)          
          
            |             
Highway
            
城市高速
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/CNbB0bCXSl226oTj27WL_Q/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/Qq45bIAoR2eltdAh12sqag/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/eYSi9cANTiGrWPJxpbk6Gg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/gf0j0KhtQ-OLghhjtjRc-g/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/xc0t8vE6QLaxTDY746pmcA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/0V-389B3RiqHtI_oMzlEzA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/JOcVo_omS5-y0NedXiodeA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/0IN4xF0LQ8WtkRcn3CWCqQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/CxLKFvJ6Q3WxKntsSeLszA/zh-cn_image_0000002806146462.png)          
          
            |             
Minor-road
            
市区内支线等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/o-dKFZLmSG254WfSKrFZ5w/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/_K7mFEGfRLCJzGUv0bTvsg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/p-B2Sz68Tr-SP9Hiwg4jyg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/Gx6wuNl5RTuiW0QY1fOtJg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/CgRK24AISP-HfVMq6TQthw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/9StkgWiwSTylOhTSW6Xv3A/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/l6tTdMhPTCmI5dcdObG_bA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/44qMu4x4RPi00sTtN42o1w/zh-cn_image_0000002806146462.png)            | -          
          
            |             
National
            
国道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/tClgNQooTY-FPAaq4MOf8A/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/n4HA5yDnRR2-m1wtVv3EVQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/ATok_denSqqlKb7kVZ4IpA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/gUbcLkVMQ86l4wLKG3fhQA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/Sy9_sMMHTgiqm6pm4cxzLA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/zNi82RXmQB2rHw_3OyAK5w/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/_qVp9gdPR6mupzj1PvYsWQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/wu91u6DcTUigW0_RSwArHw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/t6cReJiFRX-SKkm3dOwWNg/zh-cn_image_0000002806146462.png)          
          
            |             
Province
            
省道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/Mpm99_j_RA6JLZUjTmQ6Tg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/QzT4p5IYS26aE2ofGbKvOw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/ZGR6WBfwTZixOS9CKVRwPw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/5cosC3WySO27X0EyUOoZIA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/eTwedXBSS9qS1wPIIhvG2w/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/SI21ojfETtWTOnGMCFKkLg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/-ZZUHel7SIG4kPJPOCuU5A/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/A6U0x24kT0CGGg574e7RZA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/n7N4y81JRl6M-xBVYDpkzQ/zh-cn_image_0000002806146462.png)          
          
            |             
Sidewalk
            
人行道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/21yMc5_BSYec-OwLbNz_5g/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/2OGnaZtqRJ29-BHo66T1JA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/il7-cpbKQ62tGlBGOVGYbA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/6htyrCL2TUyMvFvLAi6AAQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/r9urOfZ-QE6ZISfSvVTsgg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/CkiImIJ0SySVttpZ3lWrsA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/ukmhHhqcRtWRWPaWC-Nd8g/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/ZdJGjz90RdG3uueQg0URLg/zh-cn_image_0000002806146462.png)            | -          
                 
       
      
      
-        
Trafficinfo
       
        
                   
            |             
元素类型
            
Feature type
                       |             
填充颜色
            
Geometry.
            
fill.
            
color
                       |             
填充颜色
            
Labels.
            
fill.
            
color
                       |             
文本大小
            
Labels.
            
fill.
            
weight
                     
                            
            |             
Closed
            
封路
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/N0-aW26rR-mmhoboRutPjg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/hB9yKLpERQKufaXr7tYqng/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/7CWXJoDYTB2b5mIuajPUnQ/zh-cn_image_0000002806146462.png)          
                 
       
      
      
-        
Transit
       
        
                   
            |             
元素类型
            
Feature type
                       |             
填充颜色
            
Geometry.
            
fill.
            
color
                       |             
填充宽度
            
Geometry.
            
fill.
            
weight
                       |             
描边颜色
            
Geometry.
            
stroke.
            
color
                       |             
描边宽度
            
Geometry.
            
stroke.
            
weight
                       |             
填充颜色
            
Labels.
            
fill.
            
color
                       |             
文本大小
            
Labels.
            
fill.
            
weight
                       |             
描边颜色
            
Labels.
            
stroke.
            
color
                       |             
描边大小
            
Labels.
            
stroke.
            
weight
                       |             
图标类型
            
Icon.
            
icon-type
                     
                            
            |             
Airport
            
机场
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/r_ZMVLtuS1qznMqaQnY6fA/zh-cn_image_0000002806146462.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/0Gk2ohJJSxm1uMa10pdqnQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/-xsYyftLRcyn2_QvBzstTw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/o2UTnIUtTmuQFfBkD4syog/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/e-uQP8jUR0O0AMc9XjDkqg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/VBoF69TNTYSmuU6N0gIgUg/zh-cn_image_0000002806146462.png)          
          
            |             
Airport Runway
            
机场跑道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/zW_o1b6rTUCukS0OvpNSgQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/RoCpzdlYTduhNa0HOWPMRA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/KdQVHaD5QimU40KHASMqog/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/zFP2vZQjT5a3Q12OqABpDg/zh-cn_image_0000002806146462.png)            | -            | -            | -            | -            | -          
          
            |             
Airport Runway Taxiway
            
机场跑道滑行道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/4iDUdqwbSFGsWelAktbiPQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/yqsTdsz2QSKDynusEJBRhQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/Q0Rhx7nKQ2ebthkCOJsm4w/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/cEVSHbcsSPunVJre7N61bg/zh-cn_image_0000002806146462.png)            | -            | -            | -            | -            | -          
          
            |             
Bus
            
公交
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/aRsjcm9TRaqweg9hx4Ardg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/6p_CwELYSn2GafBFPdFBnA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/z-jGLA5_Qja1x32MB6x76w/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/I6oox4aQQD-Ofku14qFM6w/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/6rbhbJFpROOlC4NUglTm4w/zh-cn_image_0000002806146462.png)          
          
            |             
Ferry-line
            
航线
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/7qrb-9rQTJ2f9HqTd-HjBA/zh-cn_image_0000002806146462.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/6mRyzeOsSZOUDdk-WQJYiA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/_3lFL21nSH65qhPNKL-Paw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/Jm6gsr4KRm6K7s3aTMdfew/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/-PhD5NeASoqE1pQQ9VfUJA/zh-cn_image_0000002806146462.png)            | -          
          
            |             
Ferry-terminal
            
港口
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/jyyJ8u65TE63lxy1UEK4kA/zh-cn_image_0000002806146462.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/yFSeULKnSEOxz1dwV1xSAg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/MbTc4bjZQ36k3qcvOdKWkg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/wiGoKtwDQOqaWx9YQJHsIQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/92Lw0kw6R32SCiGYPaPCzw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/klzCdf-gRWiRpty0TG8LvQ/zh-cn_image_0000002806146462.png)          
          
            |             
Other
            
出租车、
            
出入口等
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/MsvP9ZtkRiCqsAtA9A-amg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/QysnhQrOSFeXAWWo5MaRQw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/CB0ZpjF5RT-navIEttVznQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/vfBQ2-IwQWWlPN7t6UZXJw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/0JChoAmxT4y_Bm2SJ3N2IQ/zh-cn_image_0000002806146462.png)          
          
            |             
Rail-station
            
火车站、
            
高铁站
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/o3kCVzxcSK6dLPgUU4Bb-A/zh-cn_image_0000002806146462.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/rfz4DKMCRlCck1DxB6ROYQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/avFZc3NfTfaOcs8-g_8CfQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/jntSPwbORnqrIcn158mJmg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/_uqXrrWVSxag6v27gCn3-Q/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/cHC5f3B7Re241PK7ekx8Tw/zh-cn_image_0000002806146462.png)          
          
            |             
Railway
            
铁路线、
            
高铁线
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/fsUzEfz0Rfa3bf7hCCzUOQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/CGE6XSgJSnCeJMvJsw9ZwQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/0J8AHp2sTq6JehPQwud96Q/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/YJwHLz8aQ_GOwF6Xz9V4-A/zh-cn_image_0000002806146462.png)            | -            | -            | -            | -            | -          
          
            |             
Subway
            
地铁
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/NxVqIWFcSLa_7CEzMCI5dw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/qq6Mq5R7RwKdJqBgzrs7_g/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/BsuCZYzCRF6nqScdw-oeJg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/lFg-KXfaRYG_YVXOJDlb4w/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/ji2zhyiyQBGG5-Idyb8Ddg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/O2oZOZO-TWi11dsnnhncrg/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/pD4Yw4oFTuOo7cTT6RZgtA/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/CeP031mgQY2V1EIYtjMvSw/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/GF8SmwT2QfKbDnJuya9y2g/zh-cn_image_0000002806146462.png)          
          
            |             
Traffic_light
            
交通灯
                       | -            | -            | -            | -            | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/ieGKNJZTR1q7eRb27xigug/zh-cn_image_0000002806146462.png)          
                 
       
      
      
-        
Water
       
        
                   
            |             
元素类型
            
Feature type
                       |             
填充颜色
            
Geometry.
            
fill.
            
color
                       |             
填充颜色
            
Labels.
            
fill.
            
color
                       |             
文本大小
            
Labels.
            
fill.
            
weight
                     
                            
            |             
Ocean
            
水系、海洋、湖泊、河流
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/0KoSkEuaSVSC0cHK5hOejQ/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/uT74A1koSWWT_nrHyjesig/zh-cn_image_0000002806146462.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/enURESJvSwe0BB115nlFTA/zh-cn_image_0000002806146462.png)
