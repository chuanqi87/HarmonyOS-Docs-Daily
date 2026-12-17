[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-style)

[]()[]()   
# 显示自定义地图
   
    
     []()[]()     
#### 场景介绍
     
本章节将向您介绍如何在应用中添加自定义样式的地图。
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/-2zygGZyTeKT-Wp87gbdTA/zh-cn_image_0000002792878130.jpg)
    
    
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
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/y-7JeAClQQqU0zpECT_AOQ/zh-cn_image_0000002821838037.png)
       
b.点击“Create map”创建自定义样式。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/a65EEgFnQX-nR_6YKDCW2Q/zh-cn_image_0000002821758039.png)
       
c.导入JSON样式文件，点击“Import”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/L9QzA1SFSze3ktmULXrzQA/zh-cn_image_0000002793038102.png)
       
d.在编辑器里修改样式。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/_Ko2AktSQwyT0XfnonW95w/zh-cn_image_0000002792878132.png)
       
e.点击“SAVE”生成预览ID，预览ID在编辑样式时会重新生成，您可以通过预览ID测试样式效果。点击“PUBLISH”发布生成样式ID，样式ID是唯一ID，一旦发布生效不会变化。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/TE-EZsY6QqmUWjoWwH9GdQ/zh-cn_image_0000002821838039.png)
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/ozCX1P4CR9Cuu4ZDE9SIZQ/zh-cn_image_0000002821758041.png)
      
      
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
         
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/azKRVn52RZSLKia_GQclFg/zh-cn_image_0000002793038104.jpg)
        
       
      
     
    
    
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
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/-FReQFPMQmCinGMTiZejuA/zh-cn_image_0000002792878134.jpg)
      
     
    
    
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
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/ZEvrX2qtS2GMRfE9rF-YGA/note_3.0-zh-cn.png)       
       
        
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
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/W37RXVn9T6aYLFBWj8dbdQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/bIgDdX3VSx-oBWX_GnZSCA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/bFs8yYQsS3C_0aumVG1-zw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/J-P5xBNLSpqK07P0DYOQng/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/lPDWz2IKQwuHGJWKUs9J1g/zh-cn_image_0000002821838041.png)          
          
            |             
Country
            
国家
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/BqlFLpBMSGCs_LoCGcl2Ig/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/qg2JBNtJQT6okFWWOQzTSw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/vB7bNvZyQ0KQOPfQ3of9fA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/i50Xg-FYRsKy54xymG5azw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/C1tz6FyyRXWCdRNrXzRhzg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/gyNCihrsQbe4LlizxB1BLw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/KA1bRCP0TDG0CYcNcWxVgA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/qkGXqb8oT2evN61jNERhFg/zh-cn_image_0000002821838041.png)            | -          
          
            |             
District
            
区/县
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/S4rGeZZNTuKXHyDYGgDgwA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/_NVyJdueSj2JU4TBaBQt1A/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/oALrKJBTRv6smFarueOYBA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/1z0XWpC6SyehYAWOJKaPlg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/ODCOZ0DVT5CbFOvI6zA3MQ/zh-cn_image_0000002821838041.png)          
          
            |             
Locality
            
乡村、城镇
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/Uz38aY-xTmOcBWDpb-GNNw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/ShdHmTF-QACmcR0mZ8c_aw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/G3I6ILT0SZaiDJm2NNKGng/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/mBnuatMKRZ6eqLdCrHQXIA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/U-SP7zW9TZqM0kzbUkizHA/zh-cn_image_0000002821838041.png)          
          
            |             
Major-city
            
1-4级城市
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/msBrAqUcQByoAH_cT23rLw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/S6Uc2L1oQKyg5RMAJ4pjSA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/cKkQLyL1THyAr4PQL5AdHg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/BGsqqJTrRVKyi2nKYkFRzg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/zzNkpq8uR2CaKYtma4_HpQ/zh-cn_image_0000002821838041.png)          
          
            |             
Province
            
省
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/8cY--YUqSti6l68OdmRwVg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/EYXPOg6bQiSm1Go_NdBBhg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/uXguAyIFRN2nFX9fwZaQow/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/8okZsEW5TtyDurmz62UX5g/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/PusoeYdPTPWrBy7kfhYCUA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/HK2n9S7fQw-oUY88_tdNdg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/ElIRkG1wTj-lxOGJL-TW8A/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/wNpm8htjQ5yOiIFFSy3heg/zh-cn_image_0000002821838041.png)            | -          
                 
       
      
      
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
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/SMZYIhvUToOzeVQF_KStPA/zh-cn_image_0000002821838041.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/QZ72aC9eRUar6xXqI_nU2A/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/o_bbCEvpSWKqZAxPF445ow/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/nnAZ1oZ0Q5WfUFGyGmBecw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/XuIL-2K7T9auL6WQYY-aBQ/zh-cn_image_0000002821838041.png)          
          
            |             
Business
            
购物中心、商业区等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/Acc_dMKrTVOLbq1GpoO6rg/zh-cn_image_0000002821838041.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/tzyj8DMFRE-yglJ5x-iyvg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/oPJQTxfsReaM-agS3roLCg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/imjSGOLOStu_S_lKS4tvzA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/zBna8gw7Taeley85vT4l8A/zh-cn_image_0000002821838041.png)          
          
            |             
College
            
学校
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/kweVp40dS3SEvy6jCoxu0g/zh-cn_image_0000002821838041.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/KHrO6gBjRP-Cnc680icerg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/xC_QDHjqSEeL_KbElMnKQg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/F0IKrjGQSl2sCRxwKK5f8g/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/Zz7rFz7YS4GvEVt6u4nipA/zh-cn_image_0000002821838041.png)          
          
            |             
Hospital
            
医院
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/bdqtTIYQRha4b8BHedZENQ/zh-cn_image_0000002821838041.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/Gjj3cVOLSUaJc-VBBZNDaw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/LyZ5Gnz_Qb-Tzfb3yWFbvA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/nnpVM_VDSc-5hZqmUkrhQA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/lM1a-FYkTX2XKxbYVSFxSA/zh-cn_image_0000002821838041.png)          
          
            |             
Human-made
            
聚集区、小区、工业区、监狱地面等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/sTLTSKkPRQuiKc3gOhWxPQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/8347uUHbSNuNuNNu1ZKgcg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/2iP5JLcwQLiFOtz76BZ28g/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/2aI4_g5zSg2ijmK7HVX0aA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/HFRfeFFcT1Sfi0GLpmMKNA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/qfVsS9r3SxKLdsC5L14wSA/zh-cn_image_0000002821838041.png)          
          
            |             
Human-made
            
建筑物
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/lBfZoNiaRdinE_0DcfYAtA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/UtAgzWqBTT2TF26r427FVQ/zh-cn_image_0000002821838041.png)            | -            | -            | -            | -          
          
            |             
Natural
            
陆地、岛屿、海滩、冰川等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/Tq8Neb2SRpqpyKUYCYXoVg/zh-cn_image_0000002821838041.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/259YYzk8Sk2a7WhhoO51Sw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/WZgx5S5KTwq30j8p-pnniA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/i2AkWRrfTZKVWWiDmamRvw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/-yG7Pg58RKuNsYEbPWi3AA/zh-cn_image_0000002821838041.png)          
          
            |             
Parkland
            
森林、公园、荒地、高尔夫球场等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/jSv1DTgFS2W-MfDj1mU_LQ/zh-cn_image_0000002821838041.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/Ey8G6fdJTtC_3ho_eAnK7Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/5XEfCF84TGCj3xcxwaf45w/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/sEEPDC3LQIeTBfWqhI6YXA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/QNVveKLMTgK7rv6P8C5LmA/zh-cn_image_0000002821838041.png)          
                 
       
      
      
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
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/YRIuv1dWRYeP8q_hGX47_A/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/2WCzWveAQN6w7ZGEoBKIGA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/ZbcEC3zTR-67Ipkn7oiYOg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/EouUWpJJSfqgOawytmMz8w/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/aAJL60UYSe6Qh970AXCAXw/zh-cn_image_0000002821838041.png)          
          
            |             
Automotive
            
汽修、充电桩、洗车等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/0jSKUqSOTumUoS8yUgIp0Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/v5TfV5rcTYOSQW2j8LvJjA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/iEABjfJsTk2nYarj9II_AQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/R0zpJKwYQdyllDsXTrC5xw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/VvGIZVg7SV6oAKo0jBwZpw/zh-cn_image_0000002821838041.png)          
          
            |             
Beauty
            
美容中心
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/eXtoljuRR7KA0abu_ashJg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/Pyjoy8nFRzmfS6MOo9mGdw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/_xLG0bofQMmj3lG1IONecQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/rEMvogXURMa0lFdpH3bEbA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/etBtUfjvTseZvmkhRI29IQ/zh-cn_image_0000002821838041.png)          
          
            |             
Business
            
公司、商业楼等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/xB_9ggRrQe2IuXe94Vzgug/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/4gvFvTgOTOWenL1PdX7URQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/BmBK_G3YS5egQKpgpZrkTw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/qsx4bPLGTHe6eenKPdVwNg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/l1lPp5C6Rm2NQ2LWAjN39A/zh-cn_image_0000002821838041.png)          
          
            |             
Eating&drinking
            
饮食快餐
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/ku8LNdP_RmaBt4HU_JAVaQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/xajJKsivR9Oi9IGGP-MuiA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/fbQrnGFmRUGi2vlXjCumJA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/0WayKnkrS4GiMkjIEs50Pg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/1JUv4YDDT-iwLBPGGPvErQ/zh-cn_image_0000002821838041.png)          
          
            |             
Health-care
            
医院、诊所、药店等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/tL3PjskuRxyiJ-rK7dDrIw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/pq4-2YlHSBGAgsvxbubzDA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/K9Ur9waSTZCalFdTuJ4wHg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/bVhLqF2kRfOga3C2AVsyHw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/YMubuwV6QQGIadrOGhAWgA/zh-cn_image_0000002821838041.png)          
          
            |             
Leisure
            
休闲娱乐
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/Fxk6AbbbSBuyF_sWVs4a0g/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/lqZ4770jR2SSfVcwL1TWAw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/nOt9Sfc8TpePJRbDdz4xzg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/f_eYMxp-Q6ufsDrE3Hg-3Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/swcObIyrSiyZo-FY6N21ug/zh-cn_image_0000002821838041.png)          
          
            |             
Lodging
            
酒店、住宿点
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/iTekjiToSOK1kGTOH5GQbQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/nDePoEB_RNG5vJ3TdB9zRQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/r5b0-Tx9RVmDOk4j_Q5PGw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/Qlyk4fCeT_-NbY_tEuBPDA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/NxtnXx_KRUSeTH7Y5DxQrw/zh-cn_image_0000002821838041.png)          
          
            |             
Miscellaneous
            
自然地物
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/EDCJzz5HQOy1asfy084dog/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/3V9T-vGwSqic9EDfbKdjFA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/SWu-thIdT2ir2BEqIbEv-A/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/KtBe4mIDT1SU-jYNKz_okQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/rBIZxYARR8WxgEz0danM8w/zh-cn_image_0000002821838041.png)          
          
            |             
Natural
            
山峰、森林等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/DHGIvRgwT4yYKCR84VhRXA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/k2djoHMtT5OpGSlkNX4c2g/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/VSzD6zxeSSWfP_PiVijaeA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/YBs0TSQBRqaq6h4tAbS2aw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/yN1XbVYDRLOcublNTT_p_w/zh-cn_image_0000002821838041.png)          
          
            |             
Public-service
            
医院、诊所、药店等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/TuyYQLE6QjyTZqR75Z4Q8g/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/gbIELUXNSFWl3pgwkfOtHg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/uj42Um17T8az2tfskOHfHQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/FGG6UQJkSPa-695Dj5IN_g/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/t6MlIDQ6TD-QUnkqO-IgIw/zh-cn_image_0000002821838041.png)          
          
            |             
Railway
            
铁路
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/Z8Jz1vd2S3GTrkKkqTtKAA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/d6is6op0Ria7fH9SM44ffQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/gVzjvYvdSCyH7y6bR4G9Fg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/3NbviCBSQKG0vv1oqi-jsQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/wBpkJKOsRTu8vjAOL6X8lA/zh-cn_image_0000002821838041.png)          
          
            |             
Shopping
            
购物中心、市场等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/tqrJf-CJTSOe-vPyQ5vNPg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/rD5mTFMoSueancLEPU0uQw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/8PwvtziTRMibJIsIeMMHkg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/_qBdNqWlSAqqSqp0eFHnsg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/RS0zDfTSRjOnURMe46x47A/zh-cn_image_0000002821838041.png)          
          
            |             
Sports-outdoor
            
户外运动、爬山、骑车等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/Za80EPGKQxiAKKiNcV3jbw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/oGsxrW3xQfKrE8dRrgA36w/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/_vhVrWFNQh2UYP9oxEV7wQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/pEMIIKowSJKhbFSa-xNN4Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/gmcKUbcsSEisfACxKWAedQ/zh-cn_image_0000002821838041.png)          
          
            |             
Tourism
            
旅游景点、历史遗迹、教堂等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/DuiMM8l1Re2XcSy-EAssww/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/puA2nWRyQ1q8Cdnid6AGkQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/gSNuDg4NQYKclEUd0koTQg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/66LY4V46Sei1IQq3iJePzA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/BfDSUISZSHWT3xeCX_RmSQ/zh-cn_image_0000002821838041.png)          
                 
       
      
      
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
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/vcGoRatFQt-Khg14IMWWoA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/3Wnt77hlSo68Chqu1Uc-mQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/ffwYLznYSpy2GJymp6mo8w/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/6Lh9KTVATh2zFLvHfxF-Yg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/P4gEL0oQRFGAFqDX43tQvQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/80bGasDAR8WiVyIU2FcsOg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/IasqI_q9TBuUQFbanORccA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/6sTgU7_uQ-KaRKjoVuIR0Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/1rjBuYqTSu2oY9WWSQavVA/zh-cn_image_0000002821838041.png)          
          
            |             
Highway
            
城市高速
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/SJ8aywrNSZKTXTK31-1WeQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/YQt83fo7T0uNV-Tk1-6zfQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/9_geuCcRSGKlGkSSXdFa1g/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/1cb-GkpcSiOAKWn2cd9tWQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/z_-IekkKSWyk2esU_fnFqw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/_VzOa5hiTIefwXyBZzSLcQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/w5Uvl3CBQYCwQnFP8Rvk6A/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/Jf3_TvMRR4Sz6MaSaROnLw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/SnNyKS53S9eTm8672myOow/zh-cn_image_0000002821838041.png)          
          
            |             
Minor-road
            
市区内支线等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/rWjTP_w-Rr2iBLZ61mFN9Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/rBd8uW6zTJqIznMqQ97DFA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/hVWguUATRmi2j8FuaKhbnw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/8CgUdPsaSOyLuTYOjhnkmw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/a2QyKfPkQuCsCpPoV9zPxQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/UtBIl5_6QMua_uiTCwaVSQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/yHht0VMhS8C3I7-sWcA3nQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/tUPptEmKR1CxUQWhQ7xmrA/zh-cn_image_0000002821838041.png)            | -          
          
            |             
National
            
国道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/eaoLn6jQSlWq_C3p7oR_-g/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/aqTRv4_8T0aHxj_gGB-ZDw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/dZYa7vYwQCi17AhA2jHMkQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/V6NF0qZ-TRS83MAb7JFECQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/ggULiCAORamJJGDlzaFzUA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/5vbUiyFzTxuriLTsHo7MzQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/zRwXOzHDQYqSSDNp5zuJ1Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/TtY-Os22RA-1zarKsaCIYw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/-n16q4v1S8CUYsY8kqGi3Q/zh-cn_image_0000002821838041.png)          
          
            |             
Province
            
省道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/jIO24y3gT06dxObZEywboA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/ZzCD0qJRSwKWAylsm84j_w/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/6sJ9LfkVRPqFonlLm6Pc9w/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/tRG0od50Qx-3WA9iFGiv_Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/O2gl8jIoTMOpXm19gwEsCA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/k08M7VM-Try4i3aorf4XzQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/CM0phiGKThqw6BrRme9z2Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/e8dk5kD5Qum5ER55ipVPDA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/wGPybzUrScK3b0yv618nAw/zh-cn_image_0000002821838041.png)          
          
            |             
Sidewalk
            
人行道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/Ai-yuBMXRyWnsRvUYZZzug/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/Qfqb7KU4S_iqS3oew_oT8w/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/IJMCuHINRT6mN7QHKO0LtA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/PXPlJePjTluOdWJ55q_2Bg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/YXFzRD2mTXKh1Huis13A8Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/Om-okH-bRzOPO9fiGLGMRg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/sUxsHcEBTYG8wt86yfbTnw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/NnRLZpfkT2OaLRk9MaYXSA/zh-cn_image_0000002821838041.png)            | -          
                 
       
      
      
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
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/dkfYba7oSJWuuar1obUv8w/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/0RJ3zamaTVqTZypfqG6_xw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/uXaMBJZ_Q_2OA3kRYYfTig/zh-cn_image_0000002821838041.png)          
                 
       
      
      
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
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/GNTJ7h67QsawDVCENcdL4g/zh-cn_image_0000002821838041.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/hi5GoxAMRx6MfadGD7DcsA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/MPppiUM5T7-TBOWbP_RwLg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/rpo-KFUhStebrdZAzONO8w/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/bGw6JAYPS1C_goyKv9ZZrw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/nGcSgUPqRd2QNxeURqh9Ug/zh-cn_image_0000002821838041.png)          
          
            |             
Airport Runway
            
机场跑道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/oTaKVmaYRjG9ac3DMW01uQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/BAojft3RQlSgfRaIjDvSiA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/8SqJl7MUR8W6OKuwb-Uw1Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/Hnri1Y4cTkSEp-nz8SR9qA/zh-cn_image_0000002821838041.png)            | -            | -            | -            | -            | -          
          
            |             
Airport Runway Taxiway
            
机场跑道滑行道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/kPEk41SiQvOea0xt-fuw7Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/Q79h-QXYToOiMjHfQK3IFg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/EJO-anoKT3azble-Kaq28Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/jbMAJDThRC-gHVWyLV-DEA/zh-cn_image_0000002821838041.png)            | -            | -            | -            | -            | -          
          
            |             
Bus
            
公交
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/CoFUIKdYQbaYltCxz9xrQg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/VBJWinSmRz-FDe26iF0BsQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/tWnnhUELQjOztJXXJWPOUQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/NPEP5HSjQMeRLUdxLlT4lg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/zOjzqOEQRNOy-jlzN3feCQ/zh-cn_image_0000002821838041.png)          
          
            |             
Ferry-line
            
航线
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/cSGg8SPgQRGNEelvFZtkQQ/zh-cn_image_0000002821838041.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/UYG413z6TRiiAFVd7Whx-w/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/_5v5R9V4QRaqJ8ofuDM_zg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/yth9gpadTWmmTRhOkI7M-w/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/D7wvdzaiThe9jDiEmQMj_g/zh-cn_image_0000002821838041.png)            | -          
          
            |             
Ferry-terminal
            
港口
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/SvxdoqoJQwmfSumEN4heBQ/zh-cn_image_0000002821838041.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/DcCjt44nTgCcoyulNKbm9g/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/64jMfeWxRmG_EzNDxUV_bA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/GQICo3TdSumivbomXYal7g/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/UmO86sv6S8GHt04VyKf36w/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/P2evmS1lTaKyJOD7Mj4Zxg/zh-cn_image_0000002821838041.png)          
          
            |             
Other
            
出租车、
            
出入口等
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/gq3dpxUSTJGtN7irIfM7_Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/B7OmuXQeRHW67vPk-DtLqg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/jbZZtPURTPqIV-yF2hlCEg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/3j10XLyvRSWDmopgIaBZyQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/Rg6_wbIORfSuelhTO6el3A/zh-cn_image_0000002821838041.png)          
          
            |             
Rail-station
            
火车站、
            
高铁站
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/KaW8s_n9QEK2J6YBMiOSIg/zh-cn_image_0000002821838041.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/LLT52IjwSzCLDvE10bYIXA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/-tzZj2IkRxW9ZVGW80zoGg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/sopm6Ef6Sn-4iyY7kfeO0Q/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/PEk7x_UNRki6DWp3CifQBg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/j1hx0exxTjiPKLgsUYkrpw/zh-cn_image_0000002821838041.png)          
          
            |             
Railway
            
铁路线、
            
高铁线
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/e9FRc7uFT3y_8OvdWCMpYA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/6Qhvh73qTxiD6yT8LIpqqg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/RpU6kaHFSVCAUE5Lz56FlQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/nTOxBgmGRNS9KEGX23_uHA/zh-cn_image_0000002821838041.png)            | -            | -            | -            | -            | -          
          
            |             
Subway
            
地铁
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/0oVJkeRuQG61McplDHVSzA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/rC1nxw1fSZyTXHHV_OxepA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/F5gGIu2xT6qyF5fXP1H4tw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/F3BSmsQzQP6o9q_dMSuQSQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/TGvJAuAPRSikxXnrEyB7Qg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/UJObTBHNSI--bsneuiBcLw/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/Vzyz7pzTRYCn2Jjz7x0UmQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/Ebcuw0VESACf8IeVZkp3JQ/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/6eaqFRKcT2uhlXUjkg_kyg/zh-cn_image_0000002821838041.png)          
          
            |             
Traffic_light
            
交通灯
                       | -            | -            | -            | -            | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/SDttFfvURv6f_kViTYcK5g/zh-cn_image_0000002821838041.png)          
                 
       
      
      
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
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/WaehhjN2SoWQCWatMHb3Vg/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/FVwa0r8iQ-qkpqrdQO6oZA/zh-cn_image_0000002821838041.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/2IHM6Jb2TNyXNMQc_ov0HA/zh-cn_image_0000002821838041.png)
