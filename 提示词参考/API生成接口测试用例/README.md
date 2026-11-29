**1.** 生成skill技能
```
帮我生成skill技能，参考规范：xxxxx\API生成接口测试用例\提示词.md，md文档参照模版：xxxx\apicase-template.md,excel文档参照模版：xxxx\apicase-template-excel.md
```

```
/skill-creator 帮我创建一 个生成用例的skill技能:
按照这个要求生成用例技能C:\Users\jieliu666\python3_code\sublime_text03\05project\HCsource\提示词参考\API生成接口测试用例
具体要求：
1、SKILL.md里面不要堆砌全部规范内容，统一引用同目录下references文件夹内的文档；
2、references文件夹存放三份规范：测试点设计规范、MD输出模板、Excel列格式说明；
3、Excel文件通过scripts目录下gen_excel.py脚本生成，SKILL文档引用该脚本；
4、Excel规则：每个接口单独一个Sheet，依据interface_key分组区分；
5、SKILL文档内完整写明输出目录结构、中间JSON数据格式、脚本执行命令；
帮我生成在C:\Users\jieliu666\python3_code\sublime_text03\05project\HCsource\.claude\skills目录下
```
**2.** 调用skill技能
```
/api-case-generator 测试点文档目录：xxx\doc\01-需求\接口文档 目录下；生成测试用例在xxx\doc\02-测试\ 目录下
```