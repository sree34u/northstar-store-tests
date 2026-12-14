class APIClient:

    def __init__(self, request_context):

        self.request = request_context

    def get(self, endpoint, **kwargs):

        return self.request.get(
            endpoint,
            **kwargs,
        )

    def post(self, endpoint, **kwargs):

        return self.request.post(
            endpoint,
            **kwargs,
        )

    def patch(self, endpoint, **kwargs):

        return self.request.patch(
            endpoint,
            **kwargs,
        )

    def delete(self, endpoint, **kwargs):

        return self.request.delete(
            endpoint,
            **kwargs,
        )