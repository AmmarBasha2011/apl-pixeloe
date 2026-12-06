"""مولّد تلقائياً — مكتبة pixeloe لـ APL.

مكتبة pixeloe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pixeloe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIXELOE_FUNCS = {
    "بيكسيلوي_باكيند_ريكويستيد_باكيند": "pixeloe.backend.requested_backend",
    "بيكسيلوي_تورتش_اوتلين_اوتلين_يكسبانسيون": "pixeloe.torch.outline.outline_expansion",
    "بيكسيلوي_تورتش_اوتلين_بولاريتي_سكور": "pixeloe.torch.outline.polarity_score",
    "بيكسيلوي_تورتش_اوتلين_نورماليز_ويغت": "pixeloe.torch.outline.normalize_weight",
    "بيكسيلوي_تورتش_بيكسيليز_بيكسيليز": "pixeloe.torch.pixelize.pixelize",
    "بيكسيلوي_تورتش_دونسكال_ك_سينترويد_باتشيد_كمينس": "pixeloe.torch.downscale.k_centroid.batched_kmeans",
    "بيكسيلوي_تورتش_دونسكال_ك_سينترويد_ك_سينترويد_دونسكال_تورتش": "pixeloe.torch.downscale.k_centroid.k_centroid_downscale_torch",
    "بيكسيلوي_تورتش_دونسكال_لانكزوس_لانكزوس_ريسيز": "pixeloe.torch.downscale.lanczos.lanczos_resize",
    "بيكسيلوي_تورتش_شاربين_لابلاسيان_لابلاسيان_شاربين": "pixeloe.torch.sharpen.laplacian.laplacian_sharpen",
    "بيكسيلوي_تورتش_شاربين_ونشارب_ونشارب_ماسك": "pixeloe.torch.sharpen.unsharp.unsharp_mask",
    "بيكسيلوي_تورتش_كولور_باراليل_خطأ_ديفوسيون": "pixeloe.torch.color.parallel_error_diffusion",
    "بيكسيلوي_تورتش_كولور_باراليل_ديثير_ويث_باليت": "pixeloe.torch.color.parallel_dither_with_palette",
    "بيكسيلوي_تورتش_كولور_جد_نيريست_باليت_كولور": "pixeloe.torch.color.find_nearest_palette_color",
    "بيكسيلوي_تورتش_كولور_جد_نيريست_باليت_كولورس_ويث_ديستانك": "pixeloe.torch.color.find_nearest_palette_colors_with_distance",
    "بيكسيلوي_تورتش_كولور_كوانتيز_اند_ديثير": "pixeloe.torch.color.quantize_and_dither",
    "بيكسيلوي_تورتش_كولور_كولور_كوانتيزاتيون_كمينس": "pixeloe.torch.color.color_quantization_kmeans",
    "بيكسيلوي_تورتش_كولور_ورديريد_ديثير": "pixeloe.torch.color.ordered_dither",
    "بيكسيلوي_تورتش_لاب_رجب_إلى_لاب": "pixeloe.torch.lab.rgb_to_lab",
    "بيكسيلوي_تورتش_لاب_لاب_إلى_رجب": "pixeloe.torch.lab.lab_to_rgb",
    "بيكسيلوي_تورتش_مينماكس_سيركل_كيرنيل": "pixeloe.torch.minmax.circle_kernel",
    "بيكسيلوي_تورتش_وتيلس_إلى_نومبي": "pixeloe.torch.utils.to_numpy",
    "بيكسيلوي_تورتش_وتيلس_بر_ريسيز": "pixeloe.torch.utils.pre_resize",
    "بيكسيلوي_تورتش_وتيلس_كومبيل_غلاف": "pixeloe.torch.utils.compile_wrapper",
    "بيكسيلوي_تورتش_وتيلس_يسيتيرابل": "pixeloe.torch.utils.isiterable",
    "بيكسيلوي_سلانج_اوتو_سيليكت_كونتيكست": "pixeloe.slang.auto.select_context",
    "بيكسيلوي_سلانج_رونتيم_باثس_ذاكرة_مؤقتة_روت": "pixeloe.slang.runtime.paths.cache_root",
    "بيكسيلوي_سلانج_رونتيم_تولتشين_بريبار_تولتشين": "pixeloe.slang.runtime.toolchain.prepare_toolchain",
    "بيكسيلوي_سلانج_رونتيم_تولتشين_ينسور_نفرتك": "pixeloe.slang.runtime.toolchain.ensure_nvrtc",
    "بيكسيلوي_سلانج_رونتيم_ريجيستري_إنشاء_كونتيكست": "pixeloe.slang.runtime.registry.create_context",
    "بيكسيلوي_سلانج_رونتيم_ريجيستري_افتراضي_باكيند": "pixeloe.slang.runtime.registry.default_backend",
    "بيكسيلوي_سلانج_رونتيم_ريجيستري_جلب_كونتيكست": "pixeloe.slang.runtime.registry.get_context",
    "بيكسيلوي_سلانج_رونتيم_كبو_تولتشين_بويلد_دل": "pixeloe.slang.runtime.cpu.toolchain.build_dll",
    "بيكسيلوي_سلانج_رونتيم_كبو_تولتشين_بويلد_ديسباتشير": "pixeloe.slang.runtime.cpu.toolchain.build_dispatcher",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست": "pixeloe.slang.runtime.cpu.context.CpuContext",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_إلى_تورتش": "pixeloe.slang.runtime.cpu.context.CpuContext.to_torch",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_امسح_وينت": "pixeloe.slang.runtime.cpu.context.CpuContext.clear_uint",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_انتظار": "pixeloe.slang.runtime.cpu.context.CpuContext.wait",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_انسخ": "pixeloe.slang.runtime.cpu.context.CpuContext.copy",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_تريم": "pixeloe.slang.runtime.cpu.context.CpuContext.trim",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_دونلود": "pixeloe.slang.runtime.cpu.context.CpuContext.download",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_ديسباتش": "pixeloe.slang.runtime.cpu.context.CpuContext.dispatch",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_ديسباتش_فلات": "pixeloe.slang.runtime.cpu.context.CpuContext.dispatch_flat",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_ريليس": "pixeloe.slang.runtime.cpu.context.CpuContext.release",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_عرض": "pixeloe.slang.runtime.cpu.context.CpuContext.view",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_فروم_تورتش": "pixeloe.slang.runtime.cpu.context.CpuContext.from_torch",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_فلوش": "pixeloe.slang.runtime.cpu.context.CpuContext.flush",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_كلون": "pixeloe.slang.runtime.cpu.context.CpuContext.clone",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_كونستانت": "pixeloe.slang.runtime.cpu.context.CpuContext.constant",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_مخزّن_كونستانت": "pixeloe.slang.runtime.cpu.context.CpuContext.cached_constant",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_كبو_كونتيكست_يمبتي": "pixeloe.slang.runtime.cpu.context.CpuContext.empty",
    "بيكسيلوي_سلانج_رونتيم_كبو_كيرنيلس_بارس_كيرنيل": "pixeloe.slang.runtime.cpu.kernels.parse_kernel",
    "بيكسيلوي_سلانج_رونتيم_كبو_كيرنيلس_بوفير_ريف": "pixeloe.slang.runtime.cpu.kernels.BufferRef",
    "بيكسيلوي_سلانج_رونتيم_كبو_كيرنيلس_شادير_هاش": "pixeloe.slang.runtime.cpu.kernels.shader_hash",
    "بيكسيلوي_سلانج_رونتيم_كبو_كيرنيلس_كبو_كيرنيل": "pixeloe.slang.runtime.cpu.kernels.CpuKernel",
    "بيكسيلوي_سلانج_رونتيم_كبو_كيرنيلس_كيرنيل_ليبراري": "pixeloe.slang.runtime.cpu.kernels.KernelLibrary",
    "بيكسيلوي_سلانج_رونتيم_كبو_كيرنيلس_كيرنيل_ليبراري_جلب": "pixeloe.slang.runtime.cpu.kernels.KernelLibrary.get",
    "بيكسيلوي_سلانج_رونتيم_كبو_كيرنيلس_كيرنيل_ليبراري_دل_مسار": "pixeloe.slang.runtime.cpu.kernels.KernelLibrary.dll_path",
    "بيكسيلوي_سلانج_رونتيم_كبو_كيرنيلس_ينتري_ونيفورمس": "pixeloe.slang.runtime.cpu.kernels.entry_uniforms",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_ديسباتش_ريكورد": "pixeloe.slang.runtime.context.DispatchRecord",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_ديفيك_اري": "pixeloe.slang.runtime.context.DeviceArray",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_ريسولف_ادابتير": "pixeloe.slang.runtime.context.resolve_adapter",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست": "pixeloe.slang.runtime.context.Context",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_أغلق": "pixeloe.slang.runtime.context.Context.close",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_إحصاءات": "pixeloe.slang.runtime.context.ContextStats",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_إحصاءات_ريسيت_بيكس": "pixeloe.slang.runtime.context.ContextStats.reset_peaks",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_إلى_تورتش": "pixeloe.slang.runtime.context.Context.to_torch",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_امسح_وينت": "pixeloe.slang.runtime.context.Context.clear_uint",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_انتظار": "pixeloe.slang.runtime.context.Context.wait",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_انسخ": "pixeloe.slang.runtime.context.Context.copy",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_تريم": "pixeloe.slang.runtime.context.Context.trim",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_دونلود": "pixeloe.slang.runtime.context.Context.download",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_ديسباتش": "pixeloe.slang.runtime.context.Context.dispatch",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_ديسباتش_فلات": "pixeloe.slang.runtime.context.Context.dispatch_flat",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_ريليس": "pixeloe.slang.runtime.context.Context.release",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_فروم_تورتش": "pixeloe.slang.runtime.context.Context.from_torch",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_فلوش": "pixeloe.slang.runtime.context.Context.flush",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_كلون": "pixeloe.slang.runtime.context.Context.clone",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_كونستانت": "pixeloe.slang.runtime.context.Context.constant",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_كيرنيل": "pixeloe.slang.runtime.context.Context.kernel",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_مخزّن_كونستانت": "pixeloe.slang.runtime.context.Context.cached_constant",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_يمبتي": "pixeloe.slang.runtime.context.Context.empty",
    "بيكسيلوي_سلانج_كلي_مين": "pixeloe.slang.cli.main",
    "بيكسيلوي_سلانج_وبس_اوتلين_اوتلين_يكسبانسيون": "pixeloe.slang.ops.outline.outline_expansion",
    "بيكسيلوي_سلانج_وبس_اوتلين_راو_ويغت": "pixeloe.slang.ops.outline.RawWeight",
    "بيكسيلوي_سلانج_وبس_اوتلين_راو_ويغت_ريليس": "pixeloe.slang.ops.outline.RawWeight.release",
    "بيكسيلوي_سلانج_وبس_اوتلين_ستروكتورينج_يليمينت": "pixeloe.slang.ops.outline.structuring_element",
    "بيكسيلوي_سلانج_وبس_اوتلين_مورف": "pixeloe.slang.ops.outline.morph",
    "بيكسيلوي_سلانج_وبس_اوتلين_نورماليزيد_ويغت": "pixeloe.slang.ops.outline.normalized_weight",
    "بيكسيلوي_سلانج_وبس_اوتلين_يكسبانسيون_ويغت": "pixeloe.slang.ops.outline.expansion_weight",
    "بيكسيلوي_سلانج_وبس_دونسكال_ك_سينترويد_دونسكال": "pixeloe.slang.ops.downscale.k_centroid_downscale",
    "بيكسيلوي_سلانج_وبس_دونسكال_كونتراست_دونسكال": "pixeloe.slang.ops.downscale.contrast_downscale",
    "بيكسيلوي_سلانج_وبس_ريدوك_إيقاف_ديف": "pixeloe.slang.ops.reduce.stop_diff",
    "بيكسيلوي_سلانج_وبس_ريدوك_سيج_مجموع": "pixeloe.slang.ops.reduce.seg_sum",
    "بيكسيلوي_سلانج_وبس_ريدوك_سيج_مينماكس": "pixeloe.slang.ops.reduce.seg_minmax",
    "بيكسيلوي_سلانج_وبس_ريدوك_لاب_مومينتس": "pixeloe.slang.ops.reduce.lab_moments",
    "بيكسيلوي_سلانج_وبس_ريسامبل_حشو_ريبليكات": "pixeloe.slang.ops.resample.pad_replicate",
    "بيكسيلوي_سلانج_وبس_ريسامبل_لانكزوس_ريسيز": "pixeloe.slang.ops.resample.lanczos_resize",
    "بيكسيلوي_سلانج_وبس_ريسامبل_وبسكال_نيريست_يكساكت": "pixeloe.slang.ops.resample.upscale_nearest_exact",
    "بيكسيلوي_سلانج_وبس_ريسامبل_ينتيربولات": "pixeloe.slang.ops.resample.interpolate",
    "بيكسيلوي_سلانج_وبس_شاربين_شاربين": "pixeloe.slang.ops.sharpen.sharpen",
    "بيكسيلوي_سلانج_وبس_شاربين_ونشارب_تابل": "pixeloe.slang.ops.sharpen.unsharp_table",
    "بيكسيلوي_سلانج_وبس_كوانت_ديثير": "pixeloe.slang.ops.quant.dither",
    "بيكسيلوي_سلانج_وبس_كوانت_كرر_تابل": "pixeloe.slang.ops.quant.repeat_table",
    "بيكسيلوي_سلانج_وبس_كوانت_كمينس": "pixeloe.slang.ops.quant.kmeans",
    "بيكسيلوي_سلانج_وبس_كوانت_كوانت_ويغتس": "pixeloe.slang.ops.quant.quant_weights",
    "بيكسيلوي_سلانج_وبس_كوانت_كوانتيز_اند_ديثير": "pixeloe.slang.ops.quant.quantize_and_dither",
    "بيكسيلوي_سلانج_وبس_كولور_افتراضي_بلور_يمبل": "pixeloe.slang.ops.color.default_blur_impl",
    "بيكسيلوي_سلانج_وبس_كولور_بلور_تابل": "pixeloe.slang.ops.color.blur_table",
    "بيكسيلوي_سلانج_وبس_كولور_بلور_ليفيل": "pixeloe.slang.ops.color.blur_level",
    "بيكسيلوي_سلانج_وبس_كولور_طابق_كولور": "pixeloe.slang.ops.color.match_color",
    "بيكسيلوي_سلانج_وبس_كولور_لاب_يماج": "pixeloe.slang.ops.color.lab_image",
    "بيكسيلوي_سلانج_وبس_كولور_لومينانك": "pixeloe.slang.ops.color.luminance",
    "بيكسيلوي_كلي_ليجاسي_اوتلين": "pixeloe.cli_legacy.outline",
    "بيكسيلوي_كلي_ليجاسي_بارس_ارجس_اوتلين_يكسبانسيون": "pixeloe.cli_legacy.parse_args_outline_expansion",
    "بيكسيلوي_كلي_ليجاسي_بارس_ارجس_بيكسيليز": "pixeloe.cli_legacy.parse_args_pixelize",
    "بيكسيلوي_كلي_ليجاسي_بيكسيليز": "pixeloe.cli_legacy.pixelize",
    "بيكسيلوي_لوجير_كولوريد_فورماتير": "pixeloe.logger.ColoredFormatter",
    "بيكسيلوي_لوجير_كولوريد_فورماتير_فورمات": "pixeloe.logger.ColoredFormatter.format",
    "بيكسيلوي_ليجاسي_اوتلين_اوتلين_يكسبانسيون": "pixeloe.legacy.outline.outline_expansion",
    "بيكسيلوي_ليجاسي_اوتلين_يكسبانسيون_ويغت": "pixeloe.legacy.outline.expansion_weight",
    "بيكسيلوي_ليجاسي_بيكسيليز_بيكسيليز": "pixeloe.legacy.pixelize.pixelize",
    "بيكسيلوي_ليجاسي_دونسكال_سينتير_سينتير_دونسكال": "pixeloe.legacy.downscale.center.center_downscale",
    "بيكسيلوي_ليجاسي_دونسكال_ك_سينترويد_ك_سينترويد_دونسكال": "pixeloe.legacy.downscale.k_centroid.k_centroid_downscale",
    "بيكسيلوي_ليجاسي_دونسكال_كونتراست_باسيد_جد_بيكسيل": "pixeloe.legacy.downscale.contrast_based.find_pixel",
    "بيكسيلوي_ليجاسي_دونسكال_كونتراست_باسيد_كونتراست_باسيد_دونسكال": "pixeloe.legacy.downscale.contrast_based.contrast_based_downscale",
    "بيكسيلوي_ليجاسي_دونسكال_كونفينتيونال_بيكوبيك": "pixeloe.legacy.downscale.conventional.bicubic",
    "بيكسيلوي_ليجاسي_دونسكال_كونفينتيونال_نيريست": "pixeloe.legacy.downscale.conventional.nearest",
    "بيكسيلوي_ليجاسي_كولور_طابق_كولور": "pixeloe.legacy.color.match_color",
    "بيكسيلوي_ليجاسي_كولور_كمينس": "pixeloe.legacy.color.kmeans",
    "بيكسيلوي_ليجاسي_كولور_كولور_ستيلينج": "pixeloe.legacy.color.color_styling",
    "بيكسيلوي_ليجاسي_كولور_كولور_كوانت": "pixeloe.legacy.color.color_quant",
    "بيكسيلوي_ليجاسي_كولور_ماكسكوفير": "pixeloe.legacy.color.maxcover",
    "بيكسيلوي_ليجاسي_كولور_وافيليت_بلور": "pixeloe.legacy.color.wavelet_blur",
    "بيكسيلوي_ليجاسي_كولور_وافيليت_ديكومبوسيتيون": "pixeloe.legacy.color.wavelet_decomposition",
    "بيكسيلوي_ليجاسي_كولور_وافيليت_كولورفيكس": "pixeloe.legacy.color.wavelet_colorfix",
    "بيكسيلوي_ليجاسي_كولور_ويغتيد_كمينس": "pixeloe.legacy.color.weighted_kmeans",
    "بيكسيلوي_ليجاسي_وتيلس_ابلي_مقطع": "pixeloe.legacy.utils.apply_chunk",
    "بيكسيلوي_ليجاسي_وتيلس_ابلي_مقطع_تورتش": "pixeloe.legacy.utils.apply_chunk_torch",
    "بيكسيلوي_ليجاسي_وتيلس_سيجمويد": "pixeloe.legacy.utils.sigmoid",
    "بيكسيلوي_ليجاسي_وتيلس_يسيتيرابل": "pixeloe.legacy.utils.isiterable",
}

PIXELOE_CONSTS = {
    "بيكسيلوي_باكيند_ENV_VAR": "pixeloe.backend.ENV_VAR",
    "بيكسيلوي_باكيند_افتراضي": "pixeloe.backend.DEFAULT",
    "بيكسيلوي_تورتش_ينف_TORCH_كومبيل": "pixeloe.torch.env.TORCH_COMPILE",
    "بيكسيلوي_سلانج_رونتيم_كبو_كونتيكست_ROW_LEN": "pixeloe.slang.runtime.cpu.context.ROW_LEN",
    "بيكسيلوي_سلانج_رونتيم_كبو_كيرنيلس_CACHE_فيرسيون": "pixeloe.slang.runtime.cpu.kernels.CACHE_VERSION",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_ROW_LEN": "pixeloe.slang.runtime.context.ROW_LEN",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_بوفير_USAGE": "pixeloe.slang.runtime.context.BUFFER_USAGE",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_كونتيكست_MAX_كويريس": "pixeloe.slang.runtime.context.Context.MAX_QUERIES",
    "بيكسيلوي_سلانج_رونتيم_كونتيكست_نفيديا_فيندور_ID": "pixeloe.slang.runtime.context.NVIDIA_VENDOR_ID",
    "بيكسيلوي_سلانج_وبس_اوتلين_MORPH": "pixeloe.slang.ops.outline.MORPH",
    "بيكسيلوي_سلانج_وبس_اوتلين_لاتيك": "pixeloe.slang.ops.outline.LATTICE",
    "بيكسيلوي_سلانج_وبس_اوتلين_منزلق": "pixeloe.slang.ops.outline.SLIDING",
    "بيكسيلوي_سلانج_وبس_اوتلين_ويغت": "pixeloe.slang.ops.outline.WEIGHT",
    "بيكسيلوي_سلانج_وبس_دونسكال_كسينترويد": "pixeloe.slang.ops.downscale.KCENTROID",
    "بيكسيلوي_سلانج_وبس_دونسكال_كسينترويد_ITERS": "pixeloe.slang.ops.downscale.KCENTROID_ITERS",
    "بيكسيلوي_سلانج_وبس_دونسكال_كونتراست": "pixeloe.slang.ops.downscale.CONTRAST",
    "بيكسيلوي_سلانج_وبس_ريدوك_FAN": "pixeloe.slang.ops.reduce.FAN",
    "بيكسيلوي_سلانج_وبس_ريدوك_STOP": "pixeloe.slang.ops.reduce.STOP",
    "بيكسيلوي_سلانج_وبس_ريدوك_مودول": "pixeloe.slang.ops.reduce.MODULE",
    "بيكسيلوي_سلانج_وبس_ريدوك_مومينت_بيكسيلس": "pixeloe.slang.ops.reduce.MOMENT_PIXELS",
    "بيكسيلوي_سلانج_وبس_ريسامبل_مودول": "pixeloe.slang.ops.resample.MODULE",
    "بيكسيلوي_سلانج_وبس_شاربين_مودول": "pixeloe.slang.ops.sharpen.MODULE",
    "بيكسيلوي_سلانج_وبس_كوانت_ED_GROUP": "pixeloe.slang.ops.quant.ED_GROUP",
    "بيكسيلوي_سلانج_وبس_كوانت_KM_CHUNK": "pixeloe.slang.ops.quant.KM_CHUNK",
    "بيكسيلوي_سلانج_وبس_كوانت_RP_CHUNK": "pixeloe.slang.ops.quant.RP_CHUNK",
    "بيكسيلوي_سلانج_وبس_كوانت_ديثير_2": "pixeloe.slang.ops.quant.DITHER",
    "بيكسيلوي_سلانج_وبس_كوانت_كرر": "pixeloe.slang.ops.quant.REPEAT",
    "بيكسيلوي_سلانج_وبس_كوانت_كمينس_2": "pixeloe.slang.ops.quant.KMEANS",
    "بيكسيلوي_سلانج_وبس_كوانت_ويغتس": "pixeloe.slang.ops.quant.WEIGHTS",
    "بيكسيلوي_سلانج_وبس_كولور_BLUR": "pixeloe.slang.ops.color.BLUR",
    "بيكسيلوي_سلانج_وبس_كولور_BLUR_TILED": "pixeloe.slang.ops.color.BLUR_TILED",
    "بيكسيلوي_سلانج_وبس_كولور_MATCH": "pixeloe.slang.ops.color.MATCH",
    "بيكسيلوي_سلانج_وبس_كولور_كونفيرت": "pixeloe.slang.ops.color.CONVERT",
    "بيكسيلوي_سلانج_وبس_كولور_وافيليت_ليفيلس": "pixeloe.slang.ops.color.WAVELET_LEVELS",
}

IMPORT_MODULES = ['pixeloe', 'pixeloe.backend', 'pixeloe.cli_legacy', 'pixeloe.legacy.color', 'pixeloe.legacy.downscale.center', 'pixeloe.legacy.downscale.contrast_based', 'pixeloe.legacy.downscale.conventional', 'pixeloe.legacy.downscale.k_centroid', 'pixeloe.legacy.outline', 'pixeloe.legacy.pixelize', 'pixeloe.legacy.utils', 'pixeloe.logger', 'pixeloe.slang.auto', 'pixeloe.slang.cli', 'pixeloe.slang.ops.color', 'pixeloe.slang.ops.downscale', 'pixeloe.slang.ops.outline', 'pixeloe.slang.ops.quant', 'pixeloe.slang.ops.reduce', 'pixeloe.slang.ops.resample', 'pixeloe.slang.ops.sharpen', 'pixeloe.slang.pixelize', 'pixeloe.slang.runtime.context', 'pixeloe.slang.runtime.cpu.context', 'pixeloe.slang.runtime.cpu.kernels', 'pixeloe.slang.runtime.cpu.toolchain', 'pixeloe.slang.runtime.paths', 'pixeloe.slang.runtime.registry', 'pixeloe.slang.runtime.toolchain', 'pixeloe.torch.color', 'pixeloe.torch.downscale.k_centroid', 'pixeloe.torch.downscale.lanczos', 'pixeloe.torch.env', 'pixeloe.torch.lab', 'pixeloe.torch.minmax', 'pixeloe.torch.outline', 'pixeloe.torch.pixelize', 'pixeloe.torch.sharpen.laplacian', 'pixeloe.torch.sharpen.unsharp', 'pixeloe.torch.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pixeloe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIXELOE_HELP = [
    "# pixeloe - مكتبة pixeloe للغة APL",
]

_PIXELOE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pixeloe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIXELOE_CONSTS:
        return PIXELOE_CONSTS[word]
    if word in PIXELOE_FUNCS:
        return PIXELOE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIXELOE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIXELOE_TOKEN.sub(_pixeloe_replace, text)
