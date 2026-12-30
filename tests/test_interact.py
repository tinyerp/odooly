import sys

from unittest import mock
from unittest.mock import call, ANY

import odooly.run
from odooly.colorize import decolor

from ._common import FakeOdooTestCase, OdooTestCase, JsonRpcTestCase
from ._fake_odoo import MASTER_PWD, FakeOdoo, FakeUser


class _TestInteract(OdooTestCase):

    def setUp(self):
        super().setUp()
        # Hide readline module
        mock.patch.dict('sys.modules', {'readline': None}).start()
        # Hide _pyrepl module
        mock.patch.dict('sys.modules', {'_pyrepl': None}).start()
        # Force interactive flow (test stdin is not a real tty)
        mock.patch('sys.stdin.isatty', return_value=True).start()
        mock.patch('odooly.run.InteractiveClient._globals', None).start()
        self.interact = mock.patch('odooly.run._interact', wraps=odooly.run._interact).start()
        self.infunc = mock.patch('code.InteractiveConsole.raw_input').start()
        mock.patch('odooly.run.main.__defaults__', (self.interact,)).start()
        # OSError: [Errno 25] Inappropriate ioctl for device
        mock.patch('odooly.run.handle_resize').start()

    def _resp_version_info(self):
        [major, minor] = self.server_version.split('.')
        return {
            'server_version': self.server_version,
            'server_version_info': [int(major), int(minor), 0, 'final', 0, ''],
            'server_serie': self.server_version,
            'protocol_version': 1,
        }

    def assertLinesEqual(self, lines, expected):
        # Decolor lines to compare
        return self.assertSequenceEqual([decolor(line) for line in lines], expected)


class TestInteractJsonRpc(JsonRpcTestCase, _TestInteract):
    """Test interactive mode with Odoo 14."""
    protocol = 'JSON-RPC'
    server_version = '14.0'
    server = f"{OdooTestCase.server}/jsonrpc"
    startup_calls = (
        call(ANY, 'common'),
        call(ANY, 'object'),
        'common.version',
        'database.list',
    )

    def test_main(self):
        env_tuple = (self.server, 'database', 'usr', None, None)
        mock.patch('sys.argv', new=['odooly', '--env', 'demo']).start()
        read_config = mock.patch('odooly.run.InteractiveClient.get_config',
                                 return_value=env_tuple).start()
        getpass = mock.patch('odooly.environment.getpass',
                             return_value='password').start()
        self.service.database.list.return_value = ['database']
        self.service.common.login.side_effect = [17, 51]
        self.service.object.execute_kw.side_effect = [{}, {}, {}]

        # Launch interactive
        self.infunc.side_effect = [
            "client\n",
            "env\n",
            "env.sudo('gaspard')\n",
            "client.login('gaspard')\n",
            "23 + 19\n",
            EOFError('Finished')]
        odooly.run.main()

        self.assertEqual(sys.ps1, 'demo >>> ')
        self.assertEqual(sys.ps2, '     ... ')
        expected_calls = self.startup_calls + (
            ('common.login', 'database', 'usr', 'password'),
            ('object.execute_kw', 'database', 17, 'password', 'res.users', 'context_get', ()),
            ('common.login', 'database', 'gaspard', 'password'),
            ('object.execute_kw', 'database', 51, 'password', 'res.users', 'context_get', ()),
            ('object.execute_kw', 'database', 51, 'password', 'res.users', 'context_get', ()),
        )
        self.assertCalls(*expected_calls)
        self.assertEqual(getpass.call_count, 2)
        self.assertEqual(read_config.call_count, 1)
        self.assertEqual(self.interact.call_count, 1)
        outlines = self.stdout.popvalue().splitlines()
        self.assertLinesEqual(outlines[-6:], [
            f"Logged in as 'usr' with {self.protocol}",
            f"<Client '{self.server}?db=database'>",
            "<Env 'usr@database'>",
            "<Env 'gaspard@database'>",
            f"Logged in as 'gaspard' with {self.protocol}",
            "42",
        ])
        self.assertOutput(stderr='\n', startswith=True)

    def test_no_database(self):
        env_tuple = (self.server, 'missingdb', 'usr', None, None)
        mock.patch('sys.argv', new=['odooly', '--env', 'demo']).start()
        mock.patch('odooly.environment.getpass', return_value='xyz').start()
        read_config = mock.patch('odooly.run.InteractiveClient.get_config',
                                 return_value=env_tuple).start()
        self.service.database.list.return_value = ['database']

        # Launch interactive
        self.infunc.side_effect = [
            "client\n",
            "env\n",
            "env.sudo('gaspard')\n",
            "client.login('gaspard')\n",
            EOFError('Finished')]
        odooly.run.main()

        expected_calls = self.startup_calls + (
            "database.list",
            ('common.login', 'database', 'gaspard', 'xyz'),
        )
        self.assertCalls(*expected_calls)
        self.assertEqual(read_config.call_count, 1)
        outlines = self.stdout.popvalue().splitlines()
        self.assertLinesEqual(outlines[-5:], [
            "Database 'missingdb' is not available: ['database']",
            f"<Client '{self.server}?db='>",
            "<Env '@()'>",
            "Error: Not connected",
            "Error: Invalid username or password",
        ])
        self.assertOutput(stderr=ANY)

    def test_invalid_user_password(self):
        env_tuple = (self.server, 'database', 'usr', 'passwd', None)
        mock.patch('sys.argv', new=['odooly', '--env', 'demo']).start()
        mock.patch('os.environ', new={'LANG': 'fr_FR.UTF-8', 'NO_COLOR': '1'}).start()
        mock.patch('odooly.run.InteractiveClient.get_config', return_value=env_tuple).start()
        mock.patch('odooly.environment.getpass', return_value='x').start()
        self.service.database.list.return_value = ['database']
        self.service.common.login.side_effect = [17, None]
        self.service.object.execute_kw.side_effect = [{}, {}, [{'id': 42, 'model': 'abc'}]]

        # Launch interactive
        self.infunc.side_effect = [
            "env['res.company']\n",
            "client.login('gaspard')\n",
            "env['res.company']\n",
            EOFError('Finished')]
        odooly.run.main()

        def usr17(model, method, *params):
            return ('object.execute_kw', 'database', 17, 'passwd', model, method, params)

        expected_calls = self.startup_calls + (
            ('common.login', 'database', 'usr', 'passwd'),
            ('object.execute_kw', 'database', 17, 'passwd', 'res.users', 'context_get', ()),
            usr17('ir.model', 'fields_get'),
            usr17('ir.model', 'search_read', [], ('model', 'transient')),
            ('common.login', 'database', 'gaspard', 'x'),
        )
        self.assertCalls(*expected_calls)
        outlines = self.stdout.popvalue().splitlines()
        self.assertLinesEqual(outlines[-4:], [
            f"Logged in as 'usr' with {self.protocol}",
            'Model not found: res.company',
            'Error: Invalid username or password',
            'Model not found: res.company',
        ])
        self.assertOutput(stderr=ANY)

    def test_stdin_pipe(self):
        """Piped (non-tty) stdin runs as a script then exits without REPL."""
        code_snippet = 'assert env and client\nprint(env.uid + 1)\n'
        env_tuple = (self.server, 'database', 'usr', 'password', None)
        mock.patch('sys.argv', new=['odooly', '--env', 'demo']).start()
        mock.patch('sys.stdin.isatty', return_value=False).start()
        mock.patch('sys.stdin.read', return_value=code_snippet).start()
        mock.patch('odooly.run.InteractiveClient.get_config', return_value=env_tuple).start()
        self.service.database.list.return_value = ['database']
        self.service.common.login.return_value = 17
        self.service.object.execute_kw.return_value = {}

        odooly.run.main()

        self.assertEqual(self.interact.call_count, 0)
        self.assertOutput(stdout='18\n')


class TestInteract19(_TestInteract):
    """Test interactive mode with Odoo 19."""
    protocol = 'Web API'
    server_version = '19.0'
    server = f"{OdooTestCase.server}/"
    database, user, password, uid = 'database', 'usr', 'password', 17
    startup_calls = (
        ('/web/webclient/version_info', {}),
        ('/web/database/list', {}),
        ('/web/session/authenticate', {'db': database, 'login': user, 'password': password}),
        ('/json/2/res.users/context_get', {}),
        call(f'{server}doc/res.device.json', method='GET'),
    )

    def test_main(self):
        env_tuple = (self.server, self.database, self.user, None, None)
        mock.patch('sys.argv', new=['odooly', '--env', 'demo']).start()
        read_config = mock.patch('odooly.run.InteractiveClient.get_config',
                                 return_value=env_tuple).start()
        getpass = mock.patch('odooly.environment.getpass',
                             return_value=self.password).start()
        self.http_request.side_effect = [
            {'result': self._resp_version_info()},
            [],
            {'result': {'uid': 17,  'user_context': self.user_context}},
            odooly.ServerError,
            {'uid': self.uid, **self.user_context},
            #
            {'result': {'uid': 51,  'user_context': self.user_context}},
            odooly.ServerError,
            odooly.ServerError,
            {'result': {'uid': 51,  'user_context': self.user_context}},
        ]

        # Launch interactive
        self.infunc.side_effect = [
            "client\n",
            "env\n",
            "env.sudo('gaspard')\n",
            "client.login('gaspard')\n",
            "23 + 19\n",
            EOFError('Finished')]
        odooly.run.main()

        self.assertEqual(sys.ps1, 'demo >>> ')
        self.assertEqual(sys.ps2, '     ... ')
        expected_calls = self.startup_calls + (
            ('/web/session/authenticate',
             {'db': 'database', 'login': 'gaspard', 'password': 'password'}),
            ('/json/2/res.users/context_get', {}),
            call(f'{self.server}doc/res.device.json', method='GET'),
            ('/web/session/authenticate',
             {'db': 'database', 'login': 'gaspard', 'password': 'password'}),
        )
        self.assertRequests(*expected_calls)
        self.assertEqual(getpass.call_count, 2)
        self.assertEqual(read_config.call_count, 1)
        self.assertEqual(self.interact.call_count, 1)
        outlines = self.stdout.popvalue().splitlines()
        self.assertLinesEqual(outlines[-6:], [
            f"Logged in as 'usr' with {self.protocol}",
            f"<Client '{self.server}web?db=database'>",
            "<Env 'usr@database'>",
            "<Env 'gaspard@database'>",
            f"Logged in as 'gaspard' with {self.protocol}",
            "42",
        ])
        self.assertOutput(stderr='\n', startswith=True)


class TestInteractWeb19(_TestInteract, FakeOdooTestCase):
    """Test interactive mode with Odoo 19, Web API on the fake server."""
    protocol = 'Web API'
    server_version = '19.0'

    def fake_odoo(self):
        server = FakeOdoo(self.server_version, databases=['database'], users=[
            FakeUser(17, 'usr', 'passwd'),
            FakeUser(51, 'gaspard', 'gaspard'),
        ])
        del server.models['res.company']
        return server

    def test_clone_database(self):
        env_tuple = (self.server, 'database', 'usr', 'passwd', None)
        mock.patch('sys.argv', new=['odooly', '--env', 'demo']).start()
        mock.patch('odooly.run.InteractiveClient.get_config', return_value=env_tuple).start()
        self.odoo_server.hidden_databases = {'db3'}  # Excluded by 'dbfilter'

        # Launch interactive
        self.infunc.side_effect = [
            f"client.clone_database({MASTER_PWD!r}, 'db2')\n",
            "env\n",
            f"client.clone_database({MASTER_PWD!r}, 'db3')\n",
            "env\n",
            EOFError('Finished')]
        odooly.run.main()

        outlines = self.stdout.popvalue().splitlines()
        self.assertLinesEqual(outlines[-5:], [
            "Logged in as 'usr' with Web API",  # On startup
            "Logged in as 'usr' with Web API",
            "<Env 'usr@db2'>",
            "Database 'db3' was created, but the login failed",
            "<Env 'usr@db2'>",
        ])

    def test_no_database(self):
        env_tuple = (self.server, 'missingdb', 'usr', None, None)
        mock.patch('sys.argv', new=['odooly', '--env', 'demo']).start()
        mock.patch('odooly.environment.getpass', return_value='xyz').start()
        read_config = mock.patch('odooly.run.InteractiveClient.get_config',
                                 return_value=env_tuple).start()

        # Launch interactive
        self.infunc.side_effect = [
            "client\n",
            "env\n",
            "env.sudo('gaspard')\n",
            "client.login('gaspard')\n",
            EOFError('Finished')]
        odooly.run.main()

        self.assertEqual(read_config.call_count, 1)
        self.assertEqual(self.odoo_server.paths(), [
            '/web/webclient/version_info',
            '/web/database/list',
            # No database selected: the Web API tries a login without database
            # (the server selects it), while JSON-RPC prints "Error: Not connected"
            '/web',
            '/web/login',
            '/web/database/list',
            '/web/session/authenticate',
        ])
        outlines = self.stdout.popvalue().splitlines()
        self.assertLinesEqual(outlines[-5:], [
            "Database 'missingdb' is not available: ['database']",
            f"<Client '{self.server}web?db='>",
            "<Env '@()'>",
            "Error: Invalid username or password",  # JSON-RPC: "Error: Not connected"
            "Error: Invalid username or password",
        ])
        self.assertOutput(stderr=ANY)

    def test_invalid_user_password(self):
        env_tuple = (self.server, 'database', 'usr', 'passwd', None)
        mock.patch('sys.argv', new=['odooly', '--env', 'demo']).start()
        mock.patch('os.environ', new={'LANG': 'fr_FR.UTF-8', 'NO_COLOR': '1'}).start()
        mock.patch('odooly.run.InteractiveClient.get_config', return_value=env_tuple).start()
        mock.patch('odooly.environment.getpass', return_value='x').start()

        # Launch interactive
        self.infunc.side_effect = [
            "env['res.company']\n",
            "client.login('gaspard')\n",
            "env['res.company']\n",
            EOFError('Finished')]
        odooly.run.main()

        self.assertEqual(self.odoo_server.requests, [
            ('/web/webclient/version_info', None),
            ('/web/database/list', None),
            ('/web/session/authenticate', None),
            # The password is tried as an API key, for JSON-2
            ('/json/2/res.users/context_get', None),
            ('/doc/res.device.json', 'SID1'),
            ('/web/dataset/call_kw/ir.model/fields_get', 'SID1'),
            ('/web/dataset/call_kw/ir.model/search_read', 'SID1'),
            # Not allowed for a user since Odoo 15: use the model selector
            ('/web/dataset/call_kw/ir.model/get_available_models', 'SID1'),
            # Wrong password for 'gaspard'
            ('/web/session/authenticate', None),
        ])
        outlines = self.stdout.popvalue().splitlines()
        self.assertLinesEqual(outlines[-4:], [
            f"Logged in as 'usr' with {self.protocol}",
            'Model not found: res.company',
            'Error: Invalid username or password',
            'Model not found: res.company',
        ])
        self.assertOutput(stderr=ANY)
