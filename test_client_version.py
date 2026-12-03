import unittest
import httpx
from umag_client import UmagClient


class ClientVersionTests(unittest.TestCase):
    def test_login_and_store_listing_use_supported_version(self):
        calls = []
        def handle(request):
            calls.append(request.url.path)
            self.assertEqual(request.headers['client-ver'], 'angular_cabinet_20.10.2')
            self.assertEqual(request.headers['api-ver'], '1.4')
            if request.url.path.endswith('/signin'):
                return httpx.Response(200, json={'sessionToken': 'test-session'})
            self.assertEqual(request.headers['Authorization'], 'test-session')
            return httpx.Response(200, json=[{'id': 1, 'name': 'Test'}])

        client = UmagClient('test-phone', 'test-password')
        client._http.close()
        with httpx.Client(base_url='https://api.umag.kz/rest/cabinet', transport=httpx.MockTransport(handle)) as transport:
            client._http = transport
            client.login()
            self.assertEqual(client.list_stores(), [{'id': 1, 'name': 'Test'}])
        self.assertEqual(len(calls), 2)


if __name__ == '__main__':
    unittest.main()
