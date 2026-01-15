graph TD
    %% Основные узлы
    Start((BackupLabs Regression)) --> Admin[Admin Panel: Global Healthcheck]
    
    %% Уровень 1: Админка (Быстрый чек)
    Admin --> C79974{Service Status Active?}
    Admin --> C79975[Platform Widgets: Check Success %]
    
    %% Уровень 2: Критические пути (Happy Path)
    C79974 -- Yes --> Critical[Critical User Path]
    
    subgraph "High Priority (Smoke)"
    Critical --> OAuth[OAuth & Connect: GitHub/Jira/Trello]
    Critical --> Backup[Manual Backup Now: C79320]
    Critical --> Restore[Restore to {New_Obj}: C79923]
    end
    
    %% Уровень 3: Специфические риски платформ
    OAuth --> PlatformSpecific[Platform Constraints]
    
    subgraph "Platform Quirks"
    PlatformSpecific --> Shopify[Shopify: Order Sync & Billing]
    PlatformSpecific --> Notion[Notion: Manual Page Add: C79289]
    PlatformSpecific --> Trello[Trello: Permission Errors: C80784]
    PlatformSpecific --> Jira[Jira: User Count Sync]
    end
    
    %% Уровень 4: Инфраструктура
    Backup --> Storage[Storage & Integrity]
    Storage --> MD5[Integrity Check]
    Storage --> S3[AWS Regions: Germany/UK/US/AU: C79401]
    
    %% Стилизация
    style Start fill:#f9f,stroke:#333,stroke-width:2px
    style Critical fill:#ff9,stroke:#333,stroke-width:2px
    style Admin fill:#bbf,stroke:#333,stroke-width:2px
