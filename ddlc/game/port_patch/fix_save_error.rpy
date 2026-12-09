init 1000 python:
    import copy_reg

    _PMSurface = type(renpy.display.pgrender.surface((1, 1), True))

    def _pm_reduce_surface(s):
        w, h = s.get_size()
        return (renpy.display.pgrender.surface, ((w, h), True))

    copy_reg.pickle(_PMSurface, _pm_reduce_surface)
