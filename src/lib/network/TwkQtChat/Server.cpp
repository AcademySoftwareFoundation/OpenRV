//
//  Copyright (c) 2008 Tweak Software.
//  All rights reserved.
//
//  SPDX-License-Identifier: Apache-2.0
//
//
#include <TwkQtChat/Server.h>
#include <TwkQtChat/Connection.h>
#include <QtNetwork/QtNetwork>
#include <QtNetwork/QTcpSocket>

namespace TwkQtChat
{
    using namespace std;

    Server::Server(QObject* parent, int port, ConnectionFactory fact)
        : QTcpServer(parent)
        , m_connectionFactory(fact)
    {
        int myPort = 0;
        int fallbackCount = 10;
        if (getenv("TWK_SERVER_PORT_FALLBACK_COUNT"))
        {
            fallbackCount = atoi(getenv("TWK_SERVER_PORT_FALLBACK_COUNT"));
        }

        // Disable application-wide proxy if any for this QTcpServer
        setProxy(QNetworkProxy::NoProxy);

        // A port is free when listen() on it succeeds. Probing with a client connect is unreliable:
        // on macOS 27 with Qt 6.5.3 and 6.8.3 a refused non-blocking connect reports EISCONN, so
        // waitForConnected() returns true and every free port looked taken.
        for (int p = port; p <= port + fallbackCount; ++p)
        {
            if (listen(QHostAddress::Any, p))
            {
                myPort = p;
                break;
            }
        }
        if (!myPort)
        {
            cerr << "ERROR: RvNetwork: cannot find a free network port, tried " << port << "-" << port + fallbackCount << endl;
        }
    }

    void Server::incomingConnection(qintptr socketDescriptor)
    {
        Connection* connection = 0;
        if (m_connectionFactory)
            connection = (*m_connectionFactory)(this, true);
        else
            connection = new Connection(this, true);

        connection->setSocketDescriptor(socketDescriptor);
        emit newConnection(connection);
    }

} // namespace TwkQtChat
