from src.main import main
import asyncio

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nSage shutting down...")
    except Exception as e:
        print(f"Critical error: {e}")