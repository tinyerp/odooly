Changelog
---------


3.0.10 (unreleased)
~~~~~~~~~~~~~~~~~~~

* Show the error message of the ``/web/database/*`` endpoints, e.g. for
  a wrong master password.

* Add method :meth:`Client.rename_database`.

* Tell that the database was created, when the login fails after
  :meth:`Client.create_database` or :meth:`Client.clone_database`.
  e.g. when the new database is hidden by ``dbfilter``.

* Interactive mode: ``client.login(...)`` raises an error if the login
  fails, instead of printing it.  On startup, the shell still opens.


3.0.9 (2026-11-27)
~~~~~~~~~~~~~~~~~~

* Restore the documentation, the changelog and the test helpers in the
  source distribution, missing since 3.0.7.

* Fix login when the database is bound to an anonymous Web session.
  e.g. ``odooly --demo`` failed with ``404 Not Found``.


3.0.8 (2026-11-27)
~~~~~~~~~~~~~~~~~~

* Local mode is fixed and tested with Odoo 11.0 and later.

* Fix local mode with Odoo 19: import ``odoo.http``, which initializes
  Odoo and loads the services.

* Support local mode with Odoo 20: RPC router, and database management
  with ``odoo.modules.db``.

* Fix local mode: database list and selection, and methods
  :meth:`Client.create_database`, :meth:`Client.clone_database` and
  :meth:`Client.drop_database`, with the ``db`` service.

* Fix local mode from the command line: option ``-c`` and environments
  with ``scheme = local``.  Set ``PGAPPNAME=odooly``.

* Clear error in local mode, for features which need a Webclient session:
  Superuser, :meth:`Env.session_authenticate` and ``render_pdf``.

* :meth:`InteractiveClient.from_config` switches back to the database of
  the environment, when the client is reused.

* Fix ``with_odoo()`` for a :class:`Record` and for a lazy
  :class:`RecordList`: they return the Odoo recordset.

* Fix ``render_pdf()`` for several records: the context and the options
  were ignored by Odoo.

* Fix ``render_pdf()`` when several reports match the name: select the
  report with the exact name.

* Support 2FA with Webclient session, with Odoo 14.

* Fix environment variable ``ODOOLY_DEBUG``.

* Fix ``Env.models()`` for a user with Odoo 15: retrieve all the models
  from a Reference field, because ``ir.model`` is not readable.

* Fix ``Env.models()`` for a user in local mode, with Odoo 15 and later.

* Fix error at exit in local mode, with Odoo 14 to 17.


3.0.7 (2026-11-27)
~~~~~~~~~~~~~~~~~~

* Add argument ``session_id`` to :class:`Client` and :meth:`Client.login`
  to reuse an authenticated browser session, with its ``session_id``
  cookie.  It is useful when password login is disabled, for example with
  OAuth sign-in.  Command line option ``--session-id``.

* Reuse the Webclient session of each user, when switching user or
  environment, instead of authenticating again.  When switching database,
  the previous session is not terminated anymore.

* :meth:`Env.session_destroy` terminates the session of its environment,
  instead of the current session.

* The Superuser environment reuses its session.  When this session is
  terminated, it raises an error, instead of switching another session to
  Superuser.  Call :meth:`Env.sudo` again.


3.0.6 (2026-11-18)
~~~~~~~~~~~~~~~~~~

* Propose to open PDF report after rendering.

* Ensure that a Web session is active for PDF rendering.

* Do not print a traceback when aborting ``render_pdf`` on
  user prompt.

* Add support for ``render_pdf`` for Odoo 9 and 10. Not tested.


3.0.5 (2026-11-17)
~~~~~~~~~~~~~~~~~~

* Add ``Client.report`` endpoint to generate and download reports.

* Add :meth:`Record.render_pdf` method to select and generate a report.
  Method is also available on :class:`RecordList`.

* Add ``expiration_date`` to API key, for Odoo >= 18.

* Interactive mode: method ``Client.load_test_servers`` to retrieve
  list of Runbot and Demo test servers later on.

* Do not print traceback when accessing ``Env.cr`` and related
  properties.

* Skip offline runbot instance.


3.0.4 (2026-11-15)
~~~~~~~~~~~~~~~~~~

* Rename method ``Model.access`` to :meth:`Model.has_access` to align with
  new method of Odoo 18.  For Odoo >= 18, method is also available on
  :class:`Record` and :class:`RecordList`.

* Add ``Record/RecordList`` method ``has_access`` to the known base methods.

* When ``--demo`` or ``--test`` is used, it takes precedence
  over local configuration, if two environments have the same name.

* Catch and print early error on connection.


3.0.3 (2026-11-13)
~~~~~~~~~~~~~~~~~~

* Fix: read configured environments in ``odooly.ini``


3.0.2 (2026-11-13)
~~~~~~~~~~~~~~~~~~

* Remove implicit connection to localhost when argument is missing.

* Honor ``--list`` even when standard input is not a terminal.


3.0.1 (2026-11-13)
~~~~~~~~~~~~~~~~~~

* Fix usage like ``odooly https://demo.odoo.com``.

* Fix error when more than one database exists, in non-interactive mode.

* Accept ``--env`` and ``--db`` simultaneously.

* New environment variable ``ODOOLY_USAGE`` to change or remove message
  printed when interactive shell is started.


3.0.0 (2026-11-12)
~~~~~~~~~~~~~~~~~~

**BREAKING CHANGE**: Project is no longer a single file.  It is reorganized with a traditional
package structure.  As a consequence, some import paths have to be adapted in your projects.

* Enable coloring for older Python versions.
  Use ``NO_COLOR=1`` to opt-out.

* Enable commands' history by default.  Can be changed with environment
  variable ``ODOOLY_HISTFILE``.

* Support running wheel file without installing:
  ``python odooly-3.0.0-py3-none-any.whl/odooly --version``

* Switch the project to a package structure.

* Build: migrate to pyproject.toml.

* Build: change Web theme for documentation.


2.6.9 (2026-11-06)
~~~~~~~~~~~~~~~~~~

* Parse SQL response with ``literal_eval`` to be on the safe side.


2.6.8 (2026-11-06)
~~~~~~~~~~~~~~~~~~

* Document usage with ``uv``.

* Fix ``color_py`` for Python 3.15.


2.6.7 (2026-09-23)
~~~~~~~~~~~~~~~~~~

* Color ``client`` and ``env`` with Python 3.15 too.


2.6.6 (2026-08-25)
~~~~~~~~~~~~~~~~~~

* Non-interactive mode: pipe a script, it gets executed (e.g. ``odooly --env demo < script.py``).
  Objects ``client`` and ``env`` are injected in the globals.

* Improve error handling and display.


2.6.5 (2026-04-12)
~~~~~~~~~~~~~~~~~~

* Use CSI ``\x1b[`` for colors, which is more universal than ``\x9b``.

* Handle signal SIGWINCH to adjust width of output printing.
  Replace ``cols`` with ``Printer.width`` to match output's width.


2.6.4 (2026-03-26)
~~~~~~~~~~~~~~~~~~

* Remove ``self`` from vars available in interactive mode.
  It was giving wrong suggestions in case of typing error.

* Inject ``clear`` command in built-ins for Python <= 3.12.

* Adjust ``call_kw`` path to ``/web/dataset/call_kw/<model>/<method``
  for adequate HTTP logging, and to be consistent with Odoo Web.


2.6.3 (2026-03-18)
~~~~~~~~~~~~~~~~~~

* Improve output coloring.  Do not color Python keywords and built-ins.


2.6.2 (2026-03-17)
~~~~~~~~~~~~~~~~~~

* Fix command-line parsing.


2.6.1 (2026-03-17)
~~~~~~~~~~~~~~~~~~

* Fix invocation like ``odooly https://demo.odoo.com``.


2.6.0 (2026-03-17)
~~~~~~~~~~~~~~~~~~

* Colorize interactive console with Python 3.13+.

* Switch to ``argparse`` for colored command line parser.

* Backport output coloring for Python <= 3.13.  Use environment
  variable ``FORCE_COLOR=1`` to enable it.

* Display error when identity check is not successful.

* Add method :meth:`Env.sql` to execute SQL queries as an administrator.

* Drop support for Python 3.6 and 3.7.

* Drop support for OpenERP and for Odoo 8.

* Drop support for XML-RPC protocol.  Use JSON-2 or JSON-RPC.

* Remove ``db`` Service.  Use ``Client.database`` :class:`WebAPI` instead.

* Remove ``report`` Service and workflow helpers. It was for Odoo <= 10.

* Remove option for CSV output.

* Remove ``%(...)`` formatting for :meth:`RecordList.read`.
  Use ``{...}`` instead.


2.5.8 (2026-03-11)
~~~~~~~~~~~~~~~~~~

* Change ``dir(...)`` of :class:`Record` and :class:`RecordList`
  to avoid extra API calls on readline completion.

* Json2: print details for internal server error 500.

* Print API protocol on login: JSON-2, Web API, JSON-RPC, ...


2.5.7 (2026-03-06)
~~~~~~~~~~~~~~~~~~

* Support Odoo saas-19.1.  RPC service ``Client.db`` is removed.

* Fix ``Env`` caching when API switches to JSON-2.


2.5.6 (2026-02-26)
~~~~~~~~~~~~~~~~~~

* Fix error handling.

* Fix module upgrade.

* Fix ``Env`` caching when switching between databases.

* Clear API key when re-authenticating with password.

* In case of :meth:`Client.connect` error, list known configurations.

* Optional argument ``database`` for :meth:`Client.connect`.

* Improve performance of :meth:`Model.search` when a single record
  is retrieved.

* Preserve context for lazy :class:`RecordList` evaluation.


2.5.5 (2026-02-10)
~~~~~~~~~~~~~~~~~~

* Fix :meth:`Env.refresh` to preserve base methods.

* Hide password when ``verbose`` is enabled.

* Improve error display.


2.5.4 (2026-02-09)
~~~~~~~~~~~~~~~~~~

* Fix XML-RPC methods.


2.5.3 (2026-02-09)
~~~~~~~~~~~~~~~~~~

* Odoo 19 and beyond: add documentation when using Web API
  or Json2 API.  Stored on :attr:`Model._doc` attribute.

* Odoo 19 and beyond: list methods and arguments with
  :meth:`Model._methods` or :meth:`RecordList._methods`.

* Support HTTP Basic Authentication in URL, for example
  ``odooly https://user:password@odoo.example.net/``.

* Json2: internal refactoring, to detect ``"ids"`` argument.

* Json2: fix arguments of :meth:`Record.copy`.

* Support Python 3.15.


2.5.2 (2026-01-06)
~~~~~~~~~~~~~~~~~~

* Json2: performance improvement.  Parameters of standard public
  methods are predefined.

* Json2: improve error handling, catch HTTP status 401, 403 and 404.

* Json2: set ``Accept: application/json`` HTTP header.

* Fix login with ``__system__`` user.  Note: it is not supported, and
  disabled during Odoo installation, for safety reason.
  Use :meth:`Env.sudo` or :meth:`Model.sudo` instead.


2.5.1 (2025-11-11)
~~~~~~~~~~~~~~~~~~

* Fix Json2 API.


2.5.0 (2025-11-11)
~~~~~~~~~~~~~~~~~~

* Simplify signature of :meth:`Model.search`: arguments ``order``,
  ``limit`` and ``offset`` become keyword-only, and undocumented
  argument ``reverse`` is abandoned.

* New: :meth:`Model.search` returns a :class:`RecordList` which is
  lazily evaluated. API method is called only when needed: if attributes
  are read or methods are called.  It will use `search_read` API method
  when it's adequate.

* New: extracting a part of a lazy :class:`RecordList` will not call
  API method, for simple use cases like
  ``env['account.move'].search([])[10:90]``.  It will set
  ``offset`` and ``limit`` on the prepared search instead.

* Remove undocumented :meth:`Env._web`.

* Refactor code for ``read`` field formatter.

* Refactor :class:`Record` and :class:`RecordList` constructors:
  get rid of ``__new__`` and simplify.

* Add private method :meth:`Record._invalidate_cache` to implement
  :meth:`Record.refresh`.

* Property :attr:`Client.verbose` to enable/disable logging.

* Support ``odooly https://demo.odoo.com`` for simplicity.


2.4.7 (2025-11-07)
~~~~~~~~~~~~~~~~~~

* Interactive: add possibility to change verbosity. E.g.:
  ``client._printer.cols = 180``.  Set to ``0`` to disable.

* Retrieve models when user does not have access to ``ir.model``.
  Only for Odoo 15 there's no workaround.  For Odoo >= 16 a
  method ``get_available_models`` is available to all users.

* Do not list ``transient`` models with :meth:`Env.models`.

* Enhance error management for JSON-2 API with Odoo >= 19.

* Improve type-checking for ``write`` methods.

* Handle ``fields.Serialized`` fields without error.


2.4.6 (2025-10-31)
~~~~~~~~~~~~~~~~~~

* For WebAPI and JSON-RPC, do not print traceback for common
  Odoo errors, like ``UserError`` and ``ValidationError``.

* Fix ``sudo()`` KeyError in some cases.

* Do not raise an error when a field is read on a ghost :class:`Record`.

* Fix HTTP session error when switching to a different database.


2.4.5 (2025-10-30)
~~~~~~~~~~~~~~~~~~

* Configure ``server = ...`` instead of ``scheme / host / port / protocol``.

* Better error message for ``in`` operator on :class:`RecordList`.

* Use ``display_name`` instead of ``name_get()`` for Odoo >= 8,
  because ``name_get`` is deprecated in Odoo 17 and removed in Odoo 18.

* Remove workaround not needed anymore for interactive console.
  Issue was fixed in Python source code.


2.4.4 (2025-10-16)
~~~~~~~~~~~~~~~~~~

* Support ``{...}`` string format for :meth:`RecordList.read`
  and :meth:`Model.read`.

* Use ``search_read`` method with Odoo >= 8.

* Fix cache when switching between environments.

* Use a separate HTTP session when using JSON-2 API Key.

* Change :meth:`Model.sudo` and :meth:`RecordList.sudo` to
  become Superuser, on Odoo >= 12.

* Fix ResourceWarning with Python 3.14.


2.4.3 (2025-10-12)
~~~~~~~~~~~~~~~~~~

* Add operators ``not =like`` and ``not =ilike`` for Odoo 19.

* Fix API Key authentication for RPC protocols.

* Able to connect with HTTP redirection. For example:
  ``odooly --server http://demo.odoo.com``

* Add method :meth:`Client.save` to save current environment in
  memory, with a name.  Change :meth:`Client.get_config` to a
  class method.

* Fix command line usage with a list of IDs.

* Keep ``env.user.login`` when ``env.user.refresh()`` is called.

* Obfuscate :attr:`Env.context` in cache key.


2.4.2 (2025-10-08)
~~~~~~~~~~~~~~~~~~

* Fix :meth:`Client.clone_database`.

* New method :meth:`Env.set_api_key`.


2.4.1 (2025-10-06)
~~~~~~~~~~~~~~~~~~

* Catch and format authentication error properly.

* Print errors when ``verbose`` is enabled.

* Fix 2FA authentication retry, when code is invalid.

* Fix incorrect data serialization when JSON is empty ``{}``.

* Try to login even if ``database`` is not set, with Odoo >= 10.

* Fix Web authentication for Odoo 10 to 14.

* Ask for confirmation before (un)installing dependent modules.

* Propose database selector when needed, even for JSON-2 authentication.

* Support ``--api-key`` on the command line.


2.4.0 (2025-10-03)
~~~~~~~~~~~~~~~~~~

* Store :attr:`Env.session_info` when it is retrieved with Webclient API.
  Insert ``user_context``  into ``session_info`` when RPC API is used.

* Add a database selector for Webclient API.

* Method ``exists`` becomes private with Odoo 19.

* Fix method :meth:`Env.upgrade_cancel` for Odoo 19.

* Fix parsing version of Saas instances.

* New static method :meth:`Client.get_config`

* Support JSON-2 API with Odoo >= 19.

* Configure ``api_key`` separately.  Allow to use JSON-2 even
  if ``password`` is not configured.

* New method :meth:`Env.generate_api_key` for Odoo >= 14.

* Support methods protected by ``check_identity``, for Odoo >= 14.


2.3.2 (2025-10-01)
~~~~~~~~~~~~~~~~~~

* Print HTTP error status when error occurs.

* Support ``env._web.session('get_session_info')`` as alternative to
  ``client.web_session.get_session_info()``, for example.

* When using Webclient, ``database =`` configuration becomes optional.

* Method :meth:`Model.sudo` defaults to ``'admin'`` user, instead of UID 1.

* Simplify authentication, passwords are encrypted since Odoo 12 and
  values cannot be retrieved by ``'admin'``.

* Add API overview table to the documentation: availability and authentication
  mode per Odoo version.


2.3.1 (2025-09-30)
~~~~~~~~~~~~~~~~~~

* Fix ``context_get`` arguments.

* Do not authenticate with ``/web/session/authenticate`` when
  protocol is ``jsonrpc`` or ``xmlrpc``.  It cannot authenticate API keys.

* Experimental support for 2FA with Webclient session, with Odoo >= 15.

* Fix PyPI classifiers.

* Update documentation.


2.3.0 (2025-09-29)
~~~~~~~~~~~~~~~~~~

* Support webclient :class:`WebAPI` protocol as an alternative:
  ``/web/dataset/*``, ``/web/database/*``, ...
  Webclient API is stable since Odoo 9.

* Authenticate with ``/web/session/authenticate`` by default
  and retrieve :attr:`Env.session_info`, with Odoo >= 9.

* Use Webclient API by default when ``protocol`` is not set.
  It is same as setting ``protocol = web``.

* New function :meth:`Client.drop_database`.

* New functions to create/destroy a session:
  :meth:`Env.session_authenticate` and :meth:`Env.session_destroy`.

* Drop support for Python 3.5.


2.2.1 (2025-09-24)
~~~~~~~~~~~~~~~~~~

* Support method :meth:`Model.create` with a list of values.
  With Odoo >= 12.

* Support method :meth:`RecordList.copy`.
  With Odoo >= 18.

* Extend local mode to support Odoo >= 15.

* Fix :meth:`Env.uninstall`.

* Add helper :meth:`Env.upgrade_cancel` to reset module states.


2.2.0 (2025-09-16)
~~~~~~~~~~~~~~~~~~

* Support for Odoo 17, 18 and 19.

* Support Python 3.12 and 3.13.

* Drop support for Python 2.7 and Python 3.4.

* Enable Github Actions CI. Remove Travis CI.

* Support new search operators: `any|not any|parent_of`.


2.1.9 (2019-10-02)
~~~~~~~~~~~~~~~~~~

* No change.  Re-upload to PyPI.


2.1.8 (2019-10-02)
~~~~~~~~~~~~~~~~~~

* Default location for the configuration file is the
  initial working directory.

* Enhanced syntax for method :meth:`RecordList.filtered`.
  E.g. instead of ``records.filtered(lambda r: r.type == 'active')``
  it's faster to use ``records.filtered(['type = active'])``.

* Support unary operators even for Python 3.

* Basic sequence operations on :class:`Env` instance.


2.1.7 (2019-03-20)
~~~~~~~~~~~~~~~~~~

* No change.  Re-upload to PyPI.


2.1.6 (2019-03-20)
~~~~~~~~~~~~~~~~~~

* Fix :meth:`RecordList.mapped` method with empty one2many or
  many2many fields.

* Hide arguments of ``partial`` objects.


2.1.5 (2019-02-12)
~~~~~~~~~~~~~~~~~~

* Fix new feature of 2.1.4.


2.1.4 (2019-02-12)
~~~~~~~~~~~~~~~~~~

* Support ``env['res.partner'].browse()`` and return an empty
  ``RecordList``.


2.1.3 (2019-01-09)
~~~~~~~~~~~~~~~~~~

* Fix a bug where method ``with_context`` returns an error if we update
  the values of the logged-in user before.

* Allow to call RPC method ``env['ir.default'].get(...)`` thanks to a
  passthrough in the :meth:`Model.get` method.


2.1.2 (2019-01-02)
~~~~~~~~~~~~~~~~~~

* Store the cursor :attr:`Env.cr` on the :class:`Env` instance
  in local mode.

* Drop support for Python 3.2 and 3.3.


2.1.1 (2019-01-02)
~~~~~~~~~~~~~~~~~~

* Do not call ORM method ``exists`` on an empty list because it fails
  with OpenERP.

* Provide cursor :attr:`Env.cr` in local mode, even with OpenERP
  instances.

* Optimize and fix method :meth:`RecordList.filtered`.


2.1 (2018-12-27)
~~~~~~~~~~~~~~~~

* Allow to bypass SSL verification if the server is misconfigured.
  Environment variable ``ODOOLY_SSL_UNVERIFIED=1`` is detected.

* Accept multiple command line arguments for local mode. Example:
  ``odooly -- --config path/to/odoo.conf --data-dir ./var``

* Add ``self`` to the ``globals()`` in interactive mode, to mimic
  Odoo shell.

* On login, assign the context of the user:
  ``env['res.users'].context_get()``.  Do not copy the context when
  switching database, or when connecting with a different user.

* Drop attribute ``Client.context``.  It is only available as
  :attr:`Env.context`.

* Fix hashing error when :attr:`Env.context` contains a list.

* Assign the model name to ``Record._name``.

* Fix installation/upgrade with an empty list.

* Catch error when database does not exist on login.

* Format other Odoo errors like ``DatabaseExists``.


2.0 (2018-12-12)
~~~~~~~~~~~~~~~~

* Fix cache of first ``Env`` in interactive mode.

* Correctly invalidate the cache after installing/upgrading add-ons.

* Add tests for :meth:`Model.with_context`, :meth:`Model.sudo` and
  :meth:`Env.sudo`.

* Copy the context when switching database.

* Change interactive prompt ``sys.ps2`` to ``"     ... "``.


2.0b3 (2018-12-10)
~~~~~~~~~~~~~~~~~~

* Provide :meth:`Env.sudo` in addition to same method on ``Model``,
  ``RecordList`` and ``Record`` instances.

* Workflows and method ``object.exec_workflow`` are removed in Odoo 11.

* Do not prevent login if access to ``Client.db.list()`` is denied.

* Use a cache of :class:`Env` instances.


2.0b2 (2018-12-05)
~~~~~~~~~~~~~~~~~~

* Add documentation for methods :meth:`RecordList.exists` and
  :meth:`RecordList.ensure_one`.

* Add documentation for methods :meth:`RecordList.mapped`,
  :meth:`RecordList.filtered` and :meth:`RecordList.sorted`.

* Add documentation for methods :meth:`Model.with_env`,
  :meth:`Model.sudo` and :meth:`Model.with_context`.  These methods
  are also available on :class:`RecordList` and :class:`Record`.

* Changed method ``exists`` on :class:`RecordList` and :class:`Record`
  to return record(s) instead of ids.

* Fix methods ``mapped``, ``filtered`` and ``sorted``. Add tests.

* Fix method ``RecordList.ensure_one()`` when there's identical ids
  or ``False`` values.

* Fix method ``RecordList.union(...)`` and related boolean operations.


2.0b1 (2018-12-04)
~~~~~~~~~~~~~~~~~~

* First release of Odooly, which mimics the new Odoo 8.0 API.

* Other features are copied from `ERPpeek
  <https://github.com/tinyerp/erppeek>`__ 1.7.
