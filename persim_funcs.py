"""مولّد تلقائياً — مكتبة persim لـ APL.

مكتبة persim للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية persim، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PERSIM_FUNCS = {
    "بيرسيم_بيرسيستينت_ينتروبي_بيرسيستينت_ينتروبي": "persim.persistent_entropy.persistent_entropy",
    "بيرسيم_فيسوالس_بلوت_ا_بار": "persim.visuals.plot_a_bar",
    "بيرسيم_فيسوالس_بلوت_دياجرامس": "persim.visuals.plot_diagrams",
    "بيرسيم_فيسوالس_بوتلينيك_ماتشينج": "persim.visuals.bottleneck_matching",
    "بيرسيم_فيسوالس_واسيرستين_ماتشينج": "persim.visuals.wasserstein_matching",
    "بيرسيم_لاندسكابيس_أساس_بيرس_لاندسكاب": "persim.landscapes.base.PersLandscape",
    "بيرسيم_لاندسكابيس_أساس_بيرس_لاندسكاب_ب_نورم": "persim.landscapes.base.PersLandscape.p_norm",
    "بيرسيم_لاندسكابيس_أساس_بيرس_لاندسكاب_سوب_نورم": "persim.landscapes.base.PersLandscape.sup_norm",
    "بيرسيم_لاندسكابيس_ابروكسيمات_بيرس_لاندسكاب_ابروكس": "persim.landscapes.approximate.PersLandscapeApprox",
    "بيرسيم_لاندسكابيس_ابروكسيمات_بيرس_لاندسكاب_ابروكس_ب_نورم": "persim.landscapes.approximate.PersLandscapeApprox.p_norm",
    "بيرسيم_لاندسكابيس_ابروكسيمات_بيرس_لاندسكاب_ابروكس_سوب_نورم": "persim.landscapes.approximate.PersLandscapeApprox.sup_norm",
    "بيرسيم_لاندسكابيس_ابروكسيمات_بيرس_لاندسكاب_ابروكس_قيم_إلى_أزواج": "persim.landscapes.approximate.PersLandscapeApprox.values_to_pairs",
    "بيرسيم_لاندسكابيس_ابروكسيمات_بيرس_لاندسكاب_ابروكس_كومبوت_لاندسكاب": "persim.landscapes.approximate.PersLandscapeApprox.compute_landscape",
    "بيرسيم_لاندسكابيس_اوكسيلياري_اتحاد_فالس": "persim.landscapes.auxiliary.union_vals",
    "بيرسيم_لاندسكابيس_اوكسيلياري_اتحاد_كريت_أزواج": "persim.landscapes.auxiliary.union_crit_pairs",
    "بيرسيم_لاندسكابيس_اوكسيلياري_بوس_إلى_سلوب_ينتيرب": "persim.landscapes.auxiliary.pos_to_slope_interp",
    "بيرسيم_لاندسكابيس_اوكسيلياري_سلوب_إلى_بوس_ينتيرب": "persim.landscapes.auxiliary.slope_to_pos_interp",
    "بيرسيم_لاندسكابيس_اوكسيلياري_مجموع_سلوبيس": "persim.landscapes.auxiliary.sum_slopes",
    "بيرسيم_لاندسكابيس_اوكسيلياري_ندسناب_ريجولار": "persim.landscapes.auxiliary.ndsnap_regular",
    "بيرسيم_لاندسكابيس_ترانسفورمير_بيرسيستينك_لاندسكابير": "persim.landscapes.transformer.PersistenceLandscaper",
    "بيرسيم_لاندسكابيس_ترانسفورمير_بيرسيستينك_لاندسكابير_ترانسفورم": "persim.landscapes.transformer.PersistenceLandscaper.transform",
    "بيرسيم_لاندسكابيس_ترانسفورمير_بيرسيستينك_لاندسكابير_فيت": "persim.landscapes.transformer.PersistenceLandscaper.fit",
    "بيرسيم_لاندسكابيس_تولس_ديث_فيكتور": "persim.landscapes.tools.death_vector",
    "بيرسيم_لاندسكابيس_تولس_سناب_بل": "persim.landscapes.tools.snap_pl",
    "بيرسيم_لاندسكابيس_تولس_فيكتوريز": "persim.landscapes.tools.vectorize",
    "بيرسيم_لاندسكابيس_تولس_لك_ابروكس": "persim.landscapes.tools.lc_approx",
    "بيرسيم_لاندسكابيس_تولس_متوسط_ابروكس": "persim.landscapes.tools.average_approx",
    "بيرسيم_لاندسكابيس_فيسوالس_بلوت_لاندسكاب": "persim.landscapes.visuals.plot_landscape",
    "بيرسيم_لاندسكابيس_فيسوالس_بلوت_لاندسكاب_ابروكس": "persim.landscapes.visuals.plot_landscape_approx",
    "بيرسيم_لاندسكابيس_فيسوالس_بلوت_لاندسكاب_ابروكس_سيمبل": "persim.landscapes.visuals.plot_landscape_approx_simple",
    "بيرسيم_لاندسكابيس_فيسوالس_بلوت_لاندسكاب_سيمبل": "persim.landscapes.visuals.plot_landscape_simple",
    "بيرسيم_لاندسكابيس_فيسوالس_بلوت_لاندسكاب_يكساكت": "persim.landscapes.visuals.plot_landscape_exact",
    "بيرسيم_لاندسكابيس_فيسوالس_بلوت_لاندسكاب_يكساكت_سيمبل": "persim.landscapes.visuals.plot_landscape_exact_simple",
    "بيرسيم_لاندسكابيس_يكساكت_بيرس_لاندسكاب_يكساكت": "persim.landscapes.exact.PersLandscapeExact",
    "بيرسيم_لاندسكابيس_يكساكت_بيرس_لاندسكاب_يكساكت_ب_نورم": "persim.landscapes.exact.PersLandscapeExact.p_norm",
    "بيرسيم_لاندسكابيس_يكساكت_بيرس_لاندسكاب_يكساكت_سوب_نورم": "persim.landscapes.exact.PersLandscapeExact.sup_norm",
    "بيرسيم_لاندسكابيس_يكساكت_بيرس_لاندسكاب_يكساكت_كومبوت_لاندسكاب": "persim.landscapes.exact.PersLandscapeExact.compute_landscape",
    "بيرسيم_لاندسكابيس_يكساكت_بيرس_لاندسكاب_يكساكت_كومبوت_لاندسكاب_حسب_ديبث": "persim.landscapes.exact.PersLandscapeExact.compute_landscape_by_depth",
    "بيرسيم_يماجيس_بيرس_يماج": "persim.images.PersImage",
    "بيرسيم_يماجيس_بيرس_يماج_إلى_لاندسكاب": "persim.images.PersImage.to_landscape",
    "بيرسيم_يماجيس_بيرس_يماج_ترانسفورم": "persim.images.PersImage.transform",
    "بيرسيم_يماجيس_بيرس_يماج_شو": "persim.images.PersImage.show",
    "بيرسيم_يماجيس_بيرس_يماج_كيرنيل": "persim.images.PersImage.kernel",
    "بيرسيم_يماجيس_بيرس_يماج_ويغتينج": "persim.images.PersImage.weighting",
    "بيرسيم_يماجيس_بيرسيستينك_يماجير": "persim.images.PersistenceImager",
    "بيرسيم_يماجيس_بيرسيستينك_يماجير_بلوت_دياجرام": "persim.images.PersistenceImager.plot_diagram",
    "بيرسيم_يماجيس_بيرسيستينك_يماجير_بلوت_يماج": "persim.images.PersistenceImager.plot_image",
    "بيرسيم_يماجيس_بيرسيستينك_يماجير_ترانسفورم": "persim.images.PersistenceImager.transform",
    "بيرسيم_يماجيس_بيرسيستينك_يماجير_فيت": "persim.images.PersistenceImager.fit",
    "بيرسيم_يماجيس_بيرسيستينك_يماجير_فيت_ترانسفورم": "persim.images.PersistenceImager.fit_transform",
    "بيرسيم_يماجيس_كيرنيلس_بفن_كدف": "persim.images_kernels.bvn_cdf",
    "بيرسيم_يماجيس_كيرنيلس_جاوس_ليجيندر_كواد": "persim.images_kernels.gauss_legendre_quad",
    "بيرسيم_يماجيس_كيرنيلس_جاوسيان": "persim.images_kernels.gaussian",
    "بيرسيم_يماجيس_كيرنيلس_سبفن_كدف": "persim.images_kernels.sbvn_cdf",
    "بيرسيم_يماجيس_كيرنيلس_نورم_كدف": "persim.images_kernels.norm_cdf",
    "بيرسيم_يماجيس_كيرنيلس_ونيفورم": "persim.images_kernels.uniform",
    "بيرسيم_يماجيس_ويغتس_بيرسيستينك": "persim.images_weights.persistence",
    "بيرسيم_يماجيس_ويغتس_لينير_رامب": "persim.images_weights.linear_ramp",
}

PERSIM_CONSTS = {
}

IMPORT_MODULES = ['persim', 'persim.bottleneck', 'persim.gromov_hausdorff', 'persim.heat', 'persim.images', 'persim.images_kernels', 'persim.images_weights', 'persim.landscapes.approximate', 'persim.landscapes.auxiliary', 'persim.landscapes.base', 'persim.landscapes.exact', 'persim.landscapes.tools', 'persim.landscapes.transformer', 'persim.landscapes.visuals', 'persim.persistent_entropy', 'persim.sliced_wasserstein', 'persim.visuals', 'persim.wasserstein']
IMPORT_CHECK = r"(?<![\w.])(?:persim)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PERSIM_HELP = [
    "# persim - مكتبة persim للغة APL",
]

_PERSIM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _persim_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PERSIM_CONSTS:
        return PERSIM_CONSTS[word]
    if word in PERSIM_FUNCS:
        return PERSIM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PERSIM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PERSIM_TOKEN.sub(_persim_replace, text)
