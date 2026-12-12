# encoding: utf-8
import objc
from GlyphsApp.plugins import *
from ca8f84a28ce832125 import *

class TypeSpan(ReporterPlugin):
    @objc.python_method
    def settings(self):
        self.menuName = t("plugin.menu_name")
        self._version_ok = _fd08ba0()
        if not self._version_ok:
            return
        _f15e676()
        self._record_times = {}
        self._prune_frame = 0
        self._f36208e()
        self._f343b4e()

    @objc.python_method
    def start(self):
        if not getattr(self, '_version_ok', False):
            return
        _fbca757()
        _fef3fd6(lambda timer: _fafba62())
        _f0ac1ad()
        _ff050b1()

    @objc.python_method
    def _f36208e(self):
        _f8b2363(self)

    @objc.python_method
    def _f343b4e(self):
        _f60b60c(self)

    def _sb8c753_(self, sender):
        _f2e7d2b(sender, self)

    def _s430603_(self, sender):
        _f9b85a8(sender)

    @objc.python_method
    def conditionalContextMenus(self):
        menu_items = _f11d915(self)
        return _f011e47(menu_items, self, t("plugin.menu.preferences"))

    def _sac2958_(self, sender):
        _f9a7bf4(self, 'file_display', 'hide')

    def _s8c74c3_(self, sender):
        _f9a7bf4(self, 'file_display', 'today')

    def _s4e9e56_(self, sender):
        _f9a7bf4(self, 'file_display', 'all')

    def _s866599_(self, sender):
        _f9a7bf4(self, 'master_display', 'today')

    def _s8ac32f_(self, sender):
        _f9a7bf4(self, 'master_display', 'all')

    def _s5cf3b5_(self, sender):
        _f9a7bf4(self, 'master_display', 'hide')

    def _s4427a8_(self, sender):
        _f9a7bf4(self, 'glyph_display', 'this_master_today')

    def _s9e0ec6_(self, sender):
        _f9a7bf4(self, 'glyph_display', 'this_master_all_time')

    def _s62c9d2_(self, sender):
        _f9a7bf4(self, 'glyph_display', 'all_masters_today')

    def _s10c103_(self, sender):
        _f9a7bf4(self, 'glyph_display', 'all_masters_all_time')

    def _s5ccc58_(self, sender):
        _f9a7bf4(self, 'glyph_display', 'hide')

    def _s890af4_(self, sender):
        _f9a7bf4(self, 'position', 'upperLeft')

    def _safafef_(self, sender):
        _f9a7bf4(self, 'position', 'upperCenter')

    def _s865a2d_(self, sender):
        _f9a7bf4(self, 'position', 'upperRight')

    def _sca1085_(self, sender):
        _f9a7bf4(self, 'position', 'lowerLeft')

    def _sa10fec_(self, sender):
        _f9a7bf4(self, 'position', 'lowerRight')

    def _s0c60bb_(self, sender):
        _f9a7bf4(self, 'position', 'hide_all')

    def _s463677_(self, sender):
        _f490156(self)

    def _s80d5a7_(self, sender):
        _f587c6f(self)

    @objc.python_method
    def _fa52424(self, key):
        return _fa52424(key)

    @objc.python_method
    def _f799bbd(self, key, value):
        _f799bbd(key, value)

    @objc.python_method
    def foregroundInViewCoords(self):
        _fbef649(self, self._record_times)
        _fff8d20(self, Glyphs.fonts)

    @objc.python_method
    def __file__(self):
        return __file__
