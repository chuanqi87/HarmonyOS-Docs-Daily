[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-polygon)

[]()[]()   
# 多边形
   
    
     []()[]()     
#### 场景介绍
     
本章节将向您介绍如何在地图上绘制多边形。
     
多边形主要用于标识小区、学校、商圈等封闭区域范围，同时可呈现省、市、区县等行政区域边界。
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/oD82ucE6RPiWb2pH3ol-NA/zh-cn_image_0000002838484951.jpg)
    
    
     []()[]()     
#### 接口说明
     
添加多边形功能主要由[MapPolygonOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#mappolygonoptions)、[addPolygon](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#addpolygon)和[MapPolygon](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolygon)提供，更多接口及使用方法请参见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolygon)。
     
      
               
          | 接口名          | 描述        
                      
          | [MapPolygonOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#mappolygonoptions)          | 多边形参数。        
        
          | [addPolygon](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#addpolygon)(options: [mapCommon.MapPolygonOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#mappolygonoptions)): Promise<[MapPolygon](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolygon)>          | 在地图上添加一个多边形。        
        
          | [MapPolygon](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mappolygon)          | 多边形，支持更新和查询相关属性。        
             
     
    
    
     []()[]()     
#### 开发步骤
     
      
-        
导入相关模块。
       
```typescript
import { MapComponent, mapCommon, map } from '@kit.MapKit';
import { AsyncCallback } from '@kit.BasicServicesKit';
```
      
      
-        
添加多边形，在callback方法中创建初始化参数并新建polygon。
       
```TypeScript
@Entry
@Component
struct MapPolygonDemo {
  // ...
  private mapOptions?: mapCommon.MapOptions;
  private mapController?: map.MapComponentController;
  private callback?: AsyncCallback<map.MapComponentController>;
  private mapPolygon?: map.MapPolygon;

  aboutToAppear(): void {
    // 地图初始化参数
    this.mapOptions = {
      position: {
        target: {
          latitude: 31.98,
          longitude: 118.78
        },
        zoom: 14
      }
    };
    this.callback = async (err, mapController) => {
      if (!err) {
        this.mapController = mapController;
        // 多边形初始化参数
        let polygonOptions: mapCommon.MapPolygonOptions = {
          points: [
            { longitude: 118.78, latitude: 31.975 },
            { longitude: 118.78, latitude: 31.985 },
            { longitude: 118.79, latitude: 31.985 },
            { longitude: 118.79, latitude: 31.975 }
          ],
          clickable: true,
          fillColor: 0xff00DE00,
          geodesic: false,
          strokeColor: 0xff000000,
          jointType: mapCommon.JointType.DEFAULT,
          strokeWidth: 10,
          visible: true,
          zIndex: 10
        }
        // 创建多边形
        try {
          this.mapPolygon = await this.mapController.addPolygon(polygonOptions);
        } catch (e) {
          console.error(`Failed to create the mapPolygon, code is：${e.code}, message is ${e.message}`);
        }
      } else {
        console.error(`Failed to initialize the map, code is：${err.code}, message is ${err.message}`);
      }
    };
  }

  build() {
    // ...
      Stack() {
        Column() {
          MapComponent({ mapOptions: this.mapOptions, mapCallback: this.callback });
        }.width('100%')
      }.height('100%')

      // ...
  }
}
```
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/PiOiSkK7TyWvfFjkUFzS3w/zh-cn_image_0000002810365024.jpg)
