# These type stubs are for the ty typechecker to
# understand ipython builtins that can be used in Jupyter notebooks
# without an explicit import.
def display(
    *objs,
    include=None,
    exclude=None,
    metadata=None,
    transient=None,
    display_id=None,
    **kwargs,
): ...

# `jupyter_notebook_url` is injected by AppMode
jupyter_notebook_url: str
