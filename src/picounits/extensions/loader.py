"""
Filename: loader.py

Description:
    Defines the `Loader` & `DynamicLoader` 
    for `.uiv` (unit-informed values) files.
"""

from __future__ import annotations

from math import ceil
from typing import Any
from textwrap import wrap
from shutil import get_terminal_size
from dataclasses import dataclass

from picounits.utilities.errors import AttributeNotFound, InjectionError


@dataclass(frozen=True, slots=True)
class LoaderContext:
    """ Stores the context of the loader structure """
    indent: str = ""
    in_last: bool = False
    inline: int = 4
    depth: int = 4
    columns: int = 80

    def next_level(self) -> LoaderContext:
        """ Creates context for the next level of nesting """
        new_indent = self.indent + ("    " if self.in_last else "│   ")

        return LoaderContext(new_indent, True, self.inline, self.depth-1, self.columns)

    def with_last(self, is_last: bool) -> LoaderContext:
        """ Creates context with updated last flag """
        return LoaderContext(self.indent, is_last, self.inline, self.depth, self.columns)

    def connector(self) -> str:
        """ Returns the tree connector character """
        return "└── " if self.in_last else "├── "


class Loader:
    """ Loads the values from the parser into attribute tree """
    def __init__(self, dictionary: dict[str, any], name: str | None = None) -> None:
        """ Ensures data stays in the correct category """
        self.lx_name = name

        for key, value in dictionary.items():
            # Splits the path into keys -> e.i `vacuum.meta` -> ['vacuum', 'meta']
            path_items = key.split('.')
            self._set_path(path_items, value)

    def info(
        self,
        name: str = "root",
        depth: int = 4,
        inline: int = 4,
        context: LoaderContext = None,
        is_root: bool = True
    ) -> None:
        """ Recursively prints the structure of the loader as a tree. """
        if context is None:
            # Initialize context if not provided
            columns = int(ceil(1/2 * get_terminal_size().columns))
            context = LoaderContext(inline=inline, depth=depth, columns=columns)

        if self.lx_name is not None:
            # Use class name if available
            name = self.lx_name

        # Print the current node within the tree
        if is_root:
            # Print root without connector
            print(f"{name}:.")

            # For root, children should use the same context
            child_context = context
        else:
            connector = context.connector()
            print(f"{context.indent}{connector}{name}")

            # For non-root, children get indented
            child_context = context.next_level()

        items = list(self._attributes().items())
        for index, (key, value) in enumerate(items):
            last_item = index == len(items) - 1
            self._print_child(key, value, child_context.with_last(last_item))

    def _print_child(self, key: str, value, context: LoaderContext) -> None:
        """ Prints a child node based on its type. """ 
        if context.depth < 1:
            # Returns to not exceed subfolder depth
            print(f"{context.indent}[Truncated: Max Depth]")
            return

        if isinstance(value, self.__class__):
            # Recursively print nested object
            value.info(key, inline=context.inline, context=context, is_root=False)
            return

        if isinstance(value, (list, tuple)):
            # Prints lists or tuples as a collection of entries
            self._print_collection(key, value, context)
            return

        if hasattr(value, "__len__"):
            if not isinstance(value, str) and len(value) > 1:
                # Prints non-strings with more than one entry as a collection
                self._print_collection(key, value, context)
                return

            if isinstance(value, str) and len(value) > context.columns:
                # Prints a large strings across multiple rows.
                self._print_across_rows(value, context)
                return

        leaf_connector = context.connector()
        print(f"{context.indent}{leaf_connector}{key}: {value}")

    def _print_collection(self, key: str, collection, context: LoaderContext) -> None:
        """ Prints a collection (list or tuple) with proper formatting. """
        leaf_connector = context.connector()

        # Print array in-line if within limit
        if len(collection) <= context.inline:
            print(f"{context.indent}{leaf_connector}{key}: {collection}")
            return

        # Prints arrays as multi-line objects & Get the child indent
        print(f"{context.indent}{leaf_connector}{key}: [")
        child_indent = context.next_level()

        for i, item in enumerate(collection):
            item_connector = "└── " if i == len(collection) - 1 else "├── "
            print(f"{child_indent.indent}{item_connector}{item}")

        print(f"{child_indent.indent}]")

    def _print_across_rows(self, string: str, context: LoaderContext) -> None:
        """ Prints a large string across multiple rows """
        leaf_connector = context.connector()

        # First line gets the connector & line spaces
        lines = wrap(string, width=context.columns)

        print(f"{context.indent}{leaf_connector}{lines[0]}")
        for line in lines[1:]:
            print(f"{context.indent}{len(leaf_connector) * " "}{line}")

    def _set_path(self, path_items: Any, value: Any) -> None:
        """ Loads values via attribute injection """
        node = self

        # Iterates over the `path_keys` until the destination key (last key)
        for key in path_items[:-1]:
            if not hasattr(node, key):
                setattr(node, key, self.__class__({}, name=key))

            # Sets the new node as the node_attribute
            node = getattr(node, key)

        # Fall-back for parsing dictionaries into attribute tree
        if isinstance(value, dict):
            value = self.__class__(value)

        # Injects the value under the destination key (last key)
        setattr(node, path_items[-1], value)

    def _attributes(self) -> dict:
        attributes = {}
        # Iterates over the items within the node
        for key, value in self.__dict__.items():
            if not key.startswith('lx_'):
                attributes[key] = value

        return attributes

    def __getattr__(self, key: str) -> Any:
        """ Allow dynamic attribute access """
        raise AttributeNotFound(key, self.lx_name)

    def __repr__(self) -> str:
        """ Returns the loaders direct members """
        attributes = self._attributes()

        items = ', '.join(attributes)
        if self.lx_name is None:
            return f'Paths({items})'

        return f'{self.lx_name}({items})'


class DynamicLoader(Loader):
    """ Searchable/Editable Attribute Tree based on `Loader` """
    def find(self, path: str) -> Any:
        """ Find sub-tree under requested path """
        node = self

        # Iterates over dotted path until sub-tree is found
        for key in path.split("."):
            if not hasattr(node, key):
                return None

            node = getattr(node, key)

        return node

    def inject(self, path: str, value: Any) -> None:
        """ Adds a new path with a given value """
        try:
            path_items = path.split('.')
            self._set_path(path_items, value)
        except:
            raise InjectionError(path, value) from None
