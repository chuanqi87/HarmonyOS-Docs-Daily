[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-imageprocessing-imageprocessing-colorspaceinfo)

[]()[]()   
# ImageProcessing_ColorSpaceInfo
   
    
```c
typedef struct ImageProcessing_ColorSpaceInfo {...} ImageProcessing_ColorSpaceInfo
```
    
     []()[]()     
#### 概述
     
色彩空间信息，用于色彩空间转换能力查询。
     
参考：
     
[OH_ImageProcessing_IsColorSpaceConversionSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_iscolorspaceconversionsupported), [OH_ImageProcessing_IsCompositionSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_iscompositionsupported), [OH_ImageProcessing_IsDecompositionSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_isdecompositionsupported)
     
起始版本： 13
     
相关模块： [ImageProcessing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-imageprocessing)
     
所在头文件： [image_processing_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-processing-types-h)
    
    
     []()[]()     
#### 汇总
    
    
     []()[]()     
#### [h2]成员变量
     
      
               
          | 名称          | 描述        
                      
          | int32_t metadataType          | 定义元数据类型，参考[OH_Pixelmap_HdrMetadataKey](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmap_hdrmetadatakey)。        
        
          | int32_t colorSpace          | 定义色彩空间，参考[ColorSpaceName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-color-space-manager-h#colorspacename)。        
        
          | int32_t pixelFormat          | 定义像素格式，参考[PIXEL_FORMAT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-pixelmap-native-h#pixel_format)。
