# مكتبة persim للغة APL

مكتبة persim للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `persim`.

## التثبيت

```
عمار مكتبة تحميل persim
```

أو من داخل مشروعك:

```apl
استورد persim
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `persim`، فلازم تكون متسطبة:

```
pip install persim
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 58، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيرسيم_بيرسيستينت_ينتروبي_بيرسيستينت_ينتروبي` | `persim.persistent_entropy.persistent_entropy` | دالة |
| `بيرسيم_فيسوالس_بلوت_ا_بار` | `persim.visuals.plot_a_bar` | دالة |
| `بيرسيم_فيسوالس_بلوت_دياجرامس` | `persim.visuals.plot_diagrams` | دالة |
| `بيرسيم_فيسوالس_بوتلينيك_ماتشينج` | `persim.visuals.bottleneck_matching` | دالة |
| `بيرسيم_فيسوالس_واسيرستين_ماتشينج` | `persim.visuals.wasserstein_matching` | دالة |
| `بيرسيم_لاندسكابيس_أساس_بيرس_لاندسكاب` | `persim.landscapes.base.PersLandscape` | دالة |
| `بيرسيم_لاندسكابيس_أساس_بيرس_لاندسكاب_ب_نورم` | `persim.landscapes.base.PersLandscape.p_norm` | دالة |
| `بيرسيم_لاندسكابيس_أساس_بيرس_لاندسكاب_سوب_نورم` | `persim.landscapes.base.PersLandscape.sup_norm` | دالة |
| `بيرسيم_لاندسكابيس_ابروكسيمات_بيرس_لاندسكاب_ابروكس` | `persim.landscapes.approximate.PersLandscapeApprox` | دالة |
| `بيرسيم_لاندسكابيس_ابروكسيمات_بيرس_لاندسكاب_ابروكس_ب_نورم` | `persim.landscapes.approximate.PersLandscapeApprox.p_norm` | دالة |
| `بيرسيم_لاندسكابيس_ابروكسيمات_بيرس_لاندسكاب_ابروكس_سوب_نورم` | `persim.landscapes.approximate.PersLandscapeApprox.sup_norm` | دالة |
| `بيرسيم_لاندسكابيس_ابروكسيمات_بيرس_لاندسكاب_ابروكس_قيم_إلى_أزواج` | `persim.landscapes.approximate.PersLandscapeApprox.values_to_pairs` | دالة |
| `بيرسيم_لاندسكابيس_ابروكسيمات_بيرس_لاندسكاب_ابروكس_كومبوت_لاندسكاب` | `persim.landscapes.approximate.PersLandscapeApprox.compute_landscape` | دالة |
| `بيرسيم_لاندسكابيس_اوكسيلياري_اتحاد_فالس` | `persim.landscapes.auxiliary.union_vals` | دالة |
| `بيرسيم_لاندسكابيس_اوكسيلياري_اتحاد_كريت_أزواج` | `persim.landscapes.auxiliary.union_crit_pairs` | دالة |
| `بيرسيم_لاندسكابيس_اوكسيلياري_بوس_إلى_سلوب_ينتيرب` | `persim.landscapes.auxiliary.pos_to_slope_interp` | دالة |
| `بيرسيم_لاندسكابيس_اوكسيلياري_سلوب_إلى_بوس_ينتيرب` | `persim.landscapes.auxiliary.slope_to_pos_interp` | دالة |
| `بيرسيم_لاندسكابيس_اوكسيلياري_مجموع_سلوبيس` | `persim.landscapes.auxiliary.sum_slopes` | دالة |
| `بيرسيم_لاندسكابيس_اوكسيلياري_ندسناب_ريجولار` | `persim.landscapes.auxiliary.ndsnap_regular` | دالة |
| `بيرسيم_لاندسكابيس_ترانسفورمير_بيرسيستينك_لاندسكابير` | `persim.landscapes.transformer.PersistenceLandscaper` | دالة |
| `بيرسيم_لاندسكابيس_ترانسفورمير_بيرسيستينك_لاندسكابير_ترانسفورم` | `persim.landscapes.transformer.PersistenceLandscaper.transform` | دالة |
| `بيرسيم_لاندسكابيس_ترانسفورمير_بيرسيستينك_لاندسكابير_فيت` | `persim.landscapes.transformer.PersistenceLandscaper.fit` | دالة |
| `بيرسيم_لاندسكابيس_تولس_ديث_فيكتور` | `persim.landscapes.tools.death_vector` | دالة |
| `بيرسيم_لاندسكابيس_تولس_سناب_بل` | `persim.landscapes.tools.snap_pl` | دالة |
| `بيرسيم_لاندسكابيس_تولس_فيكتوريز` | `persim.landscapes.tools.vectorize` | دالة |
| `بيرسيم_لاندسكابيس_تولس_لك_ابروكس` | `persim.landscapes.tools.lc_approx` | دالة |
| `بيرسيم_لاندسكابيس_تولس_متوسط_ابروكس` | `persim.landscapes.tools.average_approx` | دالة |
| `بيرسيم_لاندسكابيس_فيسوالس_بلوت_لاندسكاب` | `persim.landscapes.visuals.plot_landscape` | دالة |
| `بيرسيم_لاندسكابيس_فيسوالس_بلوت_لاندسكاب_ابروكس` | `persim.landscapes.visuals.plot_landscape_approx` | دالة |
| `بيرسيم_لاندسكابيس_فيسوالس_بلوت_لاندسكاب_ابروكس_سيمبل` | `persim.landscapes.visuals.plot_landscape_approx_simple` | دالة |
| `بيرسيم_لاندسكابيس_فيسوالس_بلوت_لاندسكاب_سيمبل` | `persim.landscapes.visuals.plot_landscape_simple` | دالة |
| `بيرسيم_لاندسكابيس_فيسوالس_بلوت_لاندسكاب_يكساكت` | `persim.landscapes.visuals.plot_landscape_exact` | دالة |
| `بيرسيم_لاندسكابيس_فيسوالس_بلوت_لاندسكاب_يكساكت_سيمبل` | `persim.landscapes.visuals.plot_landscape_exact_simple` | دالة |
| `بيرسيم_لاندسكابيس_يكساكت_بيرس_لاندسكاب_يكساكت` | `persim.landscapes.exact.PersLandscapeExact` | دالة |
| `بيرسيم_لاندسكابيس_يكساكت_بيرس_لاندسكاب_يكساكت_ب_نورم` | `persim.landscapes.exact.PersLandscapeExact.p_norm` | دالة |
| `بيرسيم_لاندسكابيس_يكساكت_بيرس_لاندسكاب_يكساكت_سوب_نورم` | `persim.landscapes.exact.PersLandscapeExact.sup_norm` | دالة |
| `بيرسيم_لاندسكابيس_يكساكت_بيرس_لاندسكاب_يكساكت_كومبوت_لاندسكاب` | `persim.landscapes.exact.PersLandscapeExact.compute_landscape` | دالة |
| `بيرسيم_لاندسكابيس_يكساكت_بيرس_لاندسكاب_يكساكت_كومبوت_لاندسكاب_حسب_ديبث` | `persim.landscapes.exact.PersLandscapeExact.compute_landscape_by_depth` | دالة |
| `بيرسيم_يماجيس_بيرس_يماج` | `persim.images.PersImage` | دالة |
| `بيرسيم_يماجيس_بيرس_يماج_إلى_لاندسكاب` | `persim.images.PersImage.to_landscape` | دالة |
| `بيرسيم_يماجيس_بيرس_يماج_ترانسفورم` | `persim.images.PersImage.transform` | دالة |
| `بيرسيم_يماجيس_بيرس_يماج_شو` | `persim.images.PersImage.show` | دالة |
| `بيرسيم_يماجيس_بيرس_يماج_كيرنيل` | `persim.images.PersImage.kernel` | دالة |
| `بيرسيم_يماجيس_بيرس_يماج_ويغتينج` | `persim.images.PersImage.weighting` | دالة |
| `بيرسيم_يماجيس_بيرسيستينك_يماجير` | `persim.images.PersistenceImager` | دالة |
| `بيرسيم_يماجيس_بيرسيستينك_يماجير_بلوت_دياجرام` | `persim.images.PersistenceImager.plot_diagram` | دالة |
| `بيرسيم_يماجيس_بيرسيستينك_يماجير_بلوت_يماج` | `persim.images.PersistenceImager.plot_image` | دالة |
| `بيرسيم_يماجيس_بيرسيستينك_يماجير_ترانسفورم` | `persim.images.PersistenceImager.transform` | دالة |
| `بيرسيم_يماجيس_بيرسيستينك_يماجير_فيت` | `persim.images.PersistenceImager.fit` | دالة |
| `بيرسيم_يماجيس_بيرسيستينك_يماجير_فيت_ترانسفورم` | `persim.images.PersistenceImager.fit_transform` | دالة |
| `بيرسيم_يماجيس_كيرنيلس_بفن_كدف` | `persim.images_kernels.bvn_cdf` | دالة |
| `بيرسيم_يماجيس_كيرنيلس_جاوس_ليجيندر_كواد` | `persim.images_kernels.gauss_legendre_quad` | دالة |
| `بيرسيم_يماجيس_كيرنيلس_جاوسيان` | `persim.images_kernels.gaussian` | دالة |
| `بيرسيم_يماجيس_كيرنيلس_سبفن_كدف` | `persim.images_kernels.sbvn_cdf` | دالة |
| `بيرسيم_يماجيس_كيرنيلس_نورم_كدف` | `persim.images_kernels.norm_cdf` | دالة |
| `بيرسيم_يماجيس_كيرنيلس_ونيفورم` | `persim.images_kernels.uniform` | دالة |
| `بيرسيم_يماجيس_ويغتس_بيرسيستينك` | `persim.images_weights.persistence` | دالة |
| `بيرسيم_يماجيس_ويغتس_لينير_رامب` | `persim.images_weights.linear_ramp` | دالة |
