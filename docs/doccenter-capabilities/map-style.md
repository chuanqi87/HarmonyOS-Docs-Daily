[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-style)

[]()[]()   
# 显示自定义地图
   
    
     []()[]()     
#### 场景介绍
     
本章节将向您介绍如何在应用中添加自定义样式的地图。
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/HZS3WvvaR7Kr3zADvl0iyg/zh-cn_image_0000002810524992.jpg)
    
    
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
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/l1mvbT0MRvu4FqdFjeI6vA/zh-cn_image_0000002838484925.png)
       
b.点击“Create map”创建自定义样式。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/xGQTCHTETuqHYeZDcadkWg/zh-cn_image_0000002810364998.png)
       
c.导入JSON样式文件，点击“Import”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/uT8zNaOjTs6putrEpgQBzg/zh-cn_image_0000002838524897.png)
       
d.在编辑器里修改样式。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/SWLW7TZ5QnmGYOmNgvC8VA/zh-cn_image_0000002810524994.png)
       
e.点击“SAVE”生成预览ID，预览ID在编辑样式时会重新生成，您可以通过预览ID测试样式效果。点击“PUBLISH”发布生成样式ID，样式ID是唯一ID，一旦发布生效不会变化。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/VcsWe8JPSTu43TNwzVsl2g/zh-cn_image_0000002838484927.png)
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/hbM5A_4US024QVNzx8HQ0A/zh-cn_image_0000002810365000.png)
      
      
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
         
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/2f3n7sIoTgqzgnzhG51k7w/zh-cn_image_0000002838524899.jpg)
        
       
      
     
    
    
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
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/Z3PmdJ3bReycdhWvOH7B_A/zh-cn_image_0000002810524996.jpg)
      
     
    
    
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
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/7brHF6sIQY2WyvwRvdVYyw/note_3.0-zh-cn.png)       
       
        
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
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/8KvYTTRITjCYTPdlPfrMlg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/WCYhgeoIQ0qP0U0H5junNQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/NcjCr-yXTruRP4KJ5ZsAMQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/R_xVjAU0T3yfaGlT6pEu3A/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/idMAJvWIQ6esiYR5AZ8_uw/zh-cn_image_0000002838484929.png)          
          
            |             
Country
            
国家
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/XUEOoq6LTo-n-Eo2pEsRhw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/A7WEQ7rxTeCpDkl6IydgPg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/55MHr2p5TMKKvn0JBEM0lA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/GQeg7JL5TG2ljUnB_mGe7A/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/NRH7q56VRrS-n-q-a1aPYA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/zCpRj29STfSTzw38eXxSbg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/Y1A-e2F5TIeCsOddKYpu_A/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/O72K_iuXRLqHJZTfvljH_w/zh-cn_image_0000002838484929.png)            | -          
          
            |             
District
            
区/县
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/zSIx31urQUOkC87EThVe4g/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/_cxcKB82Tsu0FeuEztTyEA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/45T2sR8ORDymrjjV0d4jcw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/202btDAgQAaST01posICow/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/Q-GXpGlHSr-6HbQh-LCrsw/zh-cn_image_0000002838484929.png)          
          
            |             
Locality
            
乡村、城镇
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/D_QWXeofS-mDyWSrJoDB4w/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/_57x6n-6TVWjJkBcc5dbLA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/tj3g28a7R72Fnv77TABxqg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/LwMOlIeGQn6PGuikO9lKmQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/FEAIvlo8SiShF9qZkazYfw/zh-cn_image_0000002838484929.png)          
          
            |             
Major-city
            
1-4级城市
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/6hVO7mSKS1W8G-xe4bGO6g/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/vvkUtv-wTjKACeLYiGYmuQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/7FxNSUmsTR2eQ7a7vvFL1g/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/v16sJHVjTQWNdaE-G8jsfg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/pkD4rreuSpmj7rqyDkUcKg/zh-cn_image_0000002838484929.png)          
          
            |             
Province
            
省
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/GYu1PXfPRYS5fzuITpt3jw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/QH4S_tX1TeufHB2gXFkTvw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/RPnRGMV8Tl6b4YoiC0KyZw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/RVNfTvKhS_6dKPTxvmwcgg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/lLGF9riWSCmbMhoaPU1NRw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/yrz2_YZaRnSuh3f1QH6HkA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/g0n0xw6GQhyypBcoiXaacw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/VTVZh0EhTx-JzK9Ffq_OVg/zh-cn_image_0000002838484929.png)            | -          
                 
       
      
      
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
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/Zkv7rCAFRrGcAxrytnXP9g/zh-cn_image_0000002838484929.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/caAHsglJTaSsnUWowWp0uQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/sG-sSK3SQVmjiXrK4RH1MQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/hOW1PYxlTbGxYVCnCBXN7Q/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/vLAqmgp_QpS0pcLJkaq3cg/zh-cn_image_0000002838484929.png)          
          
            |             
Business
            
购物中心、商业区等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/OiD0ciX1Q8ered2Nhn1UGg/zh-cn_image_0000002838484929.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/vu5eqxbtRpeywvfU7jCQBw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/T7gN5lbdTlWKoH57jO5jYg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/022lhIEeTjiv3R9C9lQaVg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/uUOyN7t5R8CfbMh5tbbNKA/zh-cn_image_0000002838484929.png)          
          
            |             
College
            
学校
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/luj34_IBRYOwUZL7dIwa1w/zh-cn_image_0000002838484929.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/Ub7ObQT_QbeH4bh7AZdrBQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/uSp2wYcbSVqgE-6CzaDBkg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/R6vmYtaCSrawB3mPUcBEwA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/UYA0OGn0Sge6Zf1SilVfeA/zh-cn_image_0000002838484929.png)          
          
            |             
Hospital
            
医院
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/ubXWionbSbWnfOV3cfLR4Q/zh-cn_image_0000002838484929.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/On32GMINT9ielPZxgcXkGA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/vJbImZPOQtSGsEu5EpKjuA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/L6_H-ProSzyaCNt1_hkveQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/8NkukgWBQ2m-EB70nAZTFw/zh-cn_image_0000002838484929.png)          
          
            |             
Human-made
            
聚集区、小区、工业区、监狱地面等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/ytyRTmGGTXWe1Ol0KD94lg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/SP8HqZ7SQGGcp8g-XiNIvw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/b7MCCmADSUS0AXhCP1cfVg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/5Xlp1toPQSyx4B9hD2B1fQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/hqoMYNIxQyG7x2aOKyD56A/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/v-KFLAHTRqeIAyXa_Tx-MQ/zh-cn_image_0000002838484929.png)          
          
            |             
Human-made
            
建筑物
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/uFG4RXWuRg2UvvUWg-35RQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/LdbcggqfQ2Wu_yyNVEJFpQ/zh-cn_image_0000002838484929.png)            | -            | -            | -            | -          
          
            |             
Natural
            
陆地、岛屿、海滩、冰川等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/m1mMi9UlRx24TQoxRjsS6Q/zh-cn_image_0000002838484929.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/TOIZ0DOSRKasidVfDomi3A/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/zl4mZuFfRfu-O6QVsCCOWg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/RkfEkS7mRPWb4vlN2kOj3g/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/SvoyGYsBQsS-g-SpVSlz7Q/zh-cn_image_0000002838484929.png)          
          
            |             
Parkland
            
森林、公园、荒地、高尔夫球场等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/_fd882T5RYSJqa6PO-HT8g/zh-cn_image_0000002838484929.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/hTbXMXXuR562NAO6R8Hbjg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/ADckXjKRTdiapclF0ORWxQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/s9Cq-Q5uRXedH5K538TV9g/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/MYQMwc5OS3yv2AFMYbD1Rg/zh-cn_image_0000002838484929.png)          
                 
       
      
      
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
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/Nv-wlfNaR4Sk_Z3iIRFIyw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/5I93WPssRRKyAsnKj68W_g/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/IIuj1UIEQkmMGP7zO9SxKw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/KPDTjFslTU-a8c2QXRbg3g/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/VoKtpl0bQ7KfvTWX7096oA/zh-cn_image_0000002838484929.png)          
          
            |             
Automotive
            
汽修、充电桩、洗车等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/SISEBKhYQfycP9NfJa0UWg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/hEgLKieTRdu1hNCyYca1pg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/FdrFaqRMTqCZRS_h8Pzf7A/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/HJDQ7c5uQxKVsdit0Wm6Gw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/1lrU2ZbIQQeo7liTzW4rqg/zh-cn_image_0000002838484929.png)          
          
            |             
Beauty
            
美容中心
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/U88FpYwFTFikXcHBnRnHFA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/g0l6A4QbTCiktP8mFK6shQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/cOFHGkg9SdG5XtYWs5u1oQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/nxnTYpN5R4eXXo-HMsCKYQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/E9dcjTy9TWmYWN-OZHXKRQ/zh-cn_image_0000002838484929.png)          
          
            |             
Business
            
公司、商业楼等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/ZV5r_Ed-Rfu5vayjj4KCUQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/LVG-l9R1Rom5vD9YIK0mHg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/FQj5CO5IRZercYeJSmcCXw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/IjgoKS0bRlmsBrKoPtTFMg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/73vaNp9ZSvmza0Kt7AL80A/zh-cn_image_0000002838484929.png)          
          
            |             
Eating&drinking
            
饮食快餐
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/KutdXWSnTT2_EwKgzSpXfw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/VnP8VWufTdy7VO6tLxAmxw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/K37vcbiTTmOCLu6-eC5r0w/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/W5qDr796Td2pkg0ikQnnvA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/QF7XqEPoTs6huogUOB4C-w/zh-cn_image_0000002838484929.png)          
          
            |             
Health-care
            
医院、诊所、药店等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/tsJYGQnRRy2VK44yQDNeSg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/FW01LdkKRbeAGymu3bGvVw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/BHEDSvjiT0ekAlynPun2Bw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/G52v0-muRa2L_Yhc4E3T7Q/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/TKmQNaoMQZq3gcF4hu6Z8Q/zh-cn_image_0000002838484929.png)          
          
            |             
Leisure
            
休闲娱乐
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/vPLhhjLnT_e4w6Sc4Ch2Sw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/wFcqEFDlTvigRnflinh_Og/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/-9mrJB3vQeSvHIoWC22-iQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/JdoM_DwESreF5pBoE626jg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/C5o_lVD8R_uqZxQKIub4Qw/zh-cn_image_0000002838484929.png)          
          
            |             
Lodging
            
酒店、住宿点
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/xibo_V52TbKCPWugzLblIg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/3jh7V7OwRUqVzAwTmlpexg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/4neFdmUuR3SvOeNfMgELDw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/iE2X-3F1Sue_rDXlsYSwow/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/EMkYspetSr6tDwxMqfz1lA/zh-cn_image_0000002838484929.png)          
          
            |             
Miscellaneous
            
自然地物
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/hRhcsVy2SR-GN7TDTSp-jg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/tHl8oQTwToOY1_VGjc9ygg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/-HxR0G8bTaGvCIjZ1binTQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/M267q5DTQWiYvR6aj7-6yw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/YFVf_2-7SkW_xdjkv_8IVw/zh-cn_image_0000002838484929.png)          
          
            |             
Natural
            
山峰、森林等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/0Dfzg5RNQYCPIks54XcJkw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/ts1cQjrSTyu3qc77Mpgc0A/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/k6MUh95cTQiVz4e8WTAZ5A/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/sUy4b8MeQYOsxCPpJR5sog/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/U8oRYKbeQ6WkVk6zuTfClQ/zh-cn_image_0000002838484929.png)          
          
            |             
Public-service
            
医院、诊所、药店等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/VlG2JC7lRCCeqT1oxOWcTg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/33U3lWACRHKrS-Gsn_UmVA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/RgT3uBh3R_SL57zi_vNUqQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/Dx_DBmp-SOWF5Zlqoy_lkw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/z1CoytDsRGa5UWqIYn2-XQ/zh-cn_image_0000002838484929.png)          
          
            |             
Railway
            
铁路
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/LEqLWrAXTfqbXlpalHgjiA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/a1LJJSksTEmOp8rT1eLF1A/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/aoMIKK0iRB2-kevY7KVaog/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/dZqvi0faQ1ibTjR-rvFp9g/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/mZcBAofpTEuOjyH7ubvmuQ/zh-cn_image_0000002838484929.png)          
          
            |             
Shopping
            
购物中心、市场等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/uyeNmgCISMC6W3p0Z2wtBw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/9qCkkintQQWpPeEaSFJaOw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/v0u5DKKXT0G4YYPr-4ptpw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/pY1ngbb9Rdi1szDdScQDtg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/yijzY7T3Q7Od7y-DGHEI-w/zh-cn_image_0000002838484929.png)          
          
            |             
Sports-outdoor
            
户外运动、爬山、骑车等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/jbMebEFqRZy8lEiq-maKQQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/G6QZwibSSZqhUHgzBGNMMw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/Z-CnwFP1Rx2C7zY5ZhZtPQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/oi0Dc1veRo61KDgB7KqwyQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/ET6NQdu4Q6WgQwQAg7lx0Q/zh-cn_image_0000002838484929.png)          
          
            |             
Tourism
            
旅游景点、历史遗迹、教堂等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/EA78XEWDSpyfiMrIeT-tMQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/UiI4S2VsQ9Gh5ospj3NLlA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/cnw3YVWvR7iws-d-Wp57Sg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/7xw6ht6bT2Glfwd61MqSdA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/we82cMmESWGA5zIQoWKyvw/zh-cn_image_0000002838484929.png)          
                 
       
      
      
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
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/U6slhH7xSzujVIMVR-MCuQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/LMnfM91JRR2Fa93FaPslAw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/SitVxKQyRiOaPFORvqP04g/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/d0Bxu6qdQFipJpaGqDXuvw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/6X4SdOxNTuWl3duRz8IwFw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/eIX3QIwYRsScnMRF3R8mJg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/s5a4jE76Qcax9JJNoGKObA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/t0kvGcdJTUG7SyvQO4WaVA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/JiCBtb1RTu6eQg7tJTOFDA/zh-cn_image_0000002838484929.png)          
          
            |             
Highway
            
城市高速
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/6EeLnpT1QPW_CE3weMw3vw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/m5Pwt3OLQp6vtmsoVSW0yA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/mLHDh4HrQGqHPWUsbHEc7A/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/l8_MyQRORBmRgd1lvvAwVw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/nm4_vE1rQt-J-qrIAQpnig/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/Z_NCpxTPRqWa23qsY9BG4A/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/TKCmovBZTGGhqbzqqLFg-A/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/kwU3hIlnSA-IXevezkCaag/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/7nRgh9TiTDek1odxrs2hng/zh-cn_image_0000002838484929.png)          
          
            |             
Minor-road
            
市区内支线等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/mG3CFd9lRRiDVsEHdJLuSw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/xX89jNqORjmOwmipwpmhFA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/_jI1Bja5SX-3AjuXJC-PlA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/wexReev1SAuKTatawG2CAQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/YZA3CudtRpyMojRmkc0_MA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/UPw4gYd2RkGa-FPix0QqdQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/G15v9PBoRbes-9QTDSJoVQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/P3PLK-OATuOuTL1p3L_4EA/zh-cn_image_0000002838484929.png)            | -          
          
            |             
National
            
国道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/6J1pCPzuQcaO8MWECCVMUA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/bzhYOO9BR-qfa0VqjyxpAA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/RqyvKAGSSSCI-ww2tCsOgA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/_dnQvcvSRqugA85v_nCqUg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/8lvFHcuCQ76WX-jmdr39Wg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/oxCtyi_HRV2H-2fJmqUf0Q/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/CS6pSgn5TAeTWjAG4UoFPA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/n9UclMZ-QWC8zM97BEup7w/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/KDUk_c6hSC2KcWbDG3kWEA/zh-cn_image_0000002838484929.png)          
          
            |             
Province
            
省道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/v-ScPY9qSYu1AJpju75JyA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/vaPSejm0QbuHr1SghuYqUQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/WcXvb2OCRiWbSxihoLfI1w/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/YF4y6rzrTOucVU2bItXPDg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/SHUT8d0-SIOyNPu3HT_gfA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/iagiHcF6S4uW19WAuTI4Qw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/buGR5gDjRGCnX-kWRuNIYw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/QJk4J0HYQhC_02EPmY1vHQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/O21r8y6MQm6-VswSArReUg/zh-cn_image_0000002838484929.png)          
          
            |             
Sidewalk
            
人行道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/9P5qEFCCTC6ikNS-LRVtGw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/DyBIkgVWQh-MoVz8MpTyTw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/0g6U1cfqR22MgImbxpH9EA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/huTDuxMkRoC52Q8tKFkNzg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/J8aQLI6fQAq_MRNzNGgP2g/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/KUoYBabJSLmfxI5EFKndYQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/3e-7nRzkTIGfXKgAn_Kd9A/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/O1qiYSFLSBO9QVCn9w94XA/zh-cn_image_0000002838484929.png)            | -          
                 
       
      
      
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
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/nSzXPStdTnGdTWS-4qVJ8w/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/mSHR1_OVT8KXH1RuQwDa6w/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/VxW_x085TGuKl2Z5nSVtaQ/zh-cn_image_0000002838484929.png)          
                 
       
      
      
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
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/vsGtwzIkSPOwqv9A2XrVDg/zh-cn_image_0000002838484929.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/tHjPKogeSKSbZy4gJnVm0g/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/Q7LZLOngTpyB_b60Op6Afg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/4qC85MTDTCyzDT0uulV2FA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/yAVxB2N5S_-Uy3MOa3EGTw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/8exVqI3NRCqWgW-am46EzQ/zh-cn_image_0000002838484929.png)          
          
            |             
Airport Runway
            
机场跑道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/qorfvTfzQLKM5tYjJ2zqAw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/RguZpIbhQVaD7w_QRHUkbw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/OsIE_0f2SSKXiPbTbCbgmA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/dZVCDumWTlqFLlRnYhhYBg/zh-cn_image_0000002838484929.png)            | -            | -            | -            | -            | -          
          
            |             
Airport Runway Taxiway
            
机场跑道滑行道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/RArWPGWxTSSXKSFuZVmvkg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/BFVKpafpRkOAg0tP4jFW9g/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/tGdCIWr5QB64uLJltej88w/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/VFFc4idbRQ2WOoKCr4Ebsw/zh-cn_image_0000002838484929.png)            | -            | -            | -            | -            | -          
          
            |             
Bus
            
公交
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/yzsGopIZRWKf7tPMcExElw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/0yEcKWU2RPGcrGWO_UASMQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/ZuGwcLzLSgWzFuuIerSldA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/gNg-ESg6Q6av_iI2I64NAQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/4KvHWJbtQwCTu70pxsXj2A/zh-cn_image_0000002838484929.png)          
          
            |             
Ferry-line
            
航线
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/Vmk-tyfPQJqhvZKQMPxQVA/zh-cn_image_0000002838484929.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/gWYD4uQ2RF2qu4S7u_1MIQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/I7rWvBoCTGa9C-hR0CfeiA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/7yKYR6_rTaWhgIxC9ZfHgA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/hbaYj71AQsq00umNtBp9Ug/zh-cn_image_0000002838484929.png)            | -          
          
            |             
Ferry-terminal
            
港口
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/Umt5mlB1Q82LW0wTxLBjvQ/zh-cn_image_0000002838484929.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/Ys8i5axMSHK-jyE9_vXvrg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/OOyMpjG2Tu-F6AmCiHljgQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/sAMoD88gQ5OXvT0NX4BYEw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/m6buSdJGSp-YPvSgNu-iOg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/cttXJDy8T96ho_WYLM_X2g/zh-cn_image_0000002838484929.png)          
          
            |             
Other
            
出租车、
            
出入口等
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/4z7Kpm8KT0igUREDGre-Ow/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/ZApGB9h0R_WPFRhBfEyxSg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/c61uWfO-RzK-liG3xr9ccQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/-yyWyNbUQKi-9NGNwUc2EA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/3bAikiQPRdaCfoVOr15SQA/zh-cn_image_0000002838484929.png)          
          
            |             
Rail-station
            
火车站、
            
高铁站
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/MvBrNReOSJqxq6-v9pSWgg/zh-cn_image_0000002838484929.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/NDYjRVrDQcWXMIgvO9B_UQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/PGBmng7TRF26U8zBmzy8GA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/h3nhC2tVTTyjzQnXtAo1kQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/ZmgS36G9Toitx5Ym_30pTA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/qOuWFY3qTd-Wdo5rFpszQA/zh-cn_image_0000002838484929.png)          
          
            |             
Railway
            
铁路线、
            
高铁线
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/4om8fULMRte8lfYT0zHgXw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/Tu_K3AHUQ2CE_a37cPGMLA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/iGAaZrQyT4ugB3BzFZmKJQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/3t2fASmOTRCOPBVpK9hWMg/zh-cn_image_0000002838484929.png)            | -            | -            | -            | -            | -          
          
            |             
Subway
            
地铁
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/QW83gpEsTK6bmSQLvRNX-A/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/-LhAH24OQQaQtuuD2i3-lQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/bKTAfyYNQJyDzhECSdI-IA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/k2fmbAX9QCCPV1MsHS-KJw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/ISiOwU1eQ7aergI5N5AETA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/2PxLc5RkSeK0LYSYv_WEZg/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/wrebxfKlRLqtAMqbrmK4tA/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/qznxGJVTQzeOjS9zYGHfGw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/S7Qwo1eHTGOmB4Lg4a1isw/zh-cn_image_0000002838484929.png)          
          
            |             
Traffic_light
            
交通灯
                       | -            | -            | -            | -            | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/SgIxn81NSKKMlnBXYjA-aA/zh-cn_image_0000002838484929.png)          
                 
       
      
      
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
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/5MbtIQHWRc68T05fYPsLDw/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/r8qttpYHTeKXgX-zWLWkTQ/zh-cn_image_0000002838484929.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/oped1IpLShumhDGcAjsLPQ/zh-cn_image_0000002838484929.png)
