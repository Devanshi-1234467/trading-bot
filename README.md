### Note on Binance Futures Testnet

During development, Binance Futures Testnet API authentication
intermittently returned `-2015 Invalid API-key, IP, or permissions`
despite correct signing and endpoint usage.

To ensure full demonstration of:
- CLI validation
- order flow
- logging
- error handling
- project structure

a mock execution mode is included.

The REST client and signing logic are fully implemented and can be
enabled by disabling mock mode when valid Futures Testnet credentials
are available.
